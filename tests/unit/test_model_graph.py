# SPDX-License-Identifier: MPL-2.0
"""The graph comparison of resolved models (REQ-REF-015, REQ-REF-016, amendment A-48).

The dumps are written by hand in the form `tools/Dump.java` writes: one element a line,
two spaces of indent for each level of ownership, `name=value` attributes and `name->target`
references.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import model_graph as graph


def model(
    names: tuple[str, str] = ("A", "B"), typing: str = "A", extra: str = ""
) -> str:
    """A package with two part definitions and one part usage typed by `typing`."""
    first, second = names
    wanted = first if typing == "A" else second
    return (
        "Namespace\n"
        "  OwningMembership\n"
        "    Package declaredName=P\n"
        "      OwningMembership\n"
        f"        PartDefinition declaredName={first}\n"
        "          FeatureMembership\n"
        "            AttributeUsage declaredName=mass\n"
        "      OwningMembership\n"
        f"        PartDefinition declaredName={second}\n"
        "      OwningMembership\n"
        "        PartUsage declaredName=x isComposite=true\n"
        "          FeatureMembership\n"
        f"            FeatureTyping type->P::{wanted}\n" + extra
    )


def test_tc_ref_025_equal_models_with_other_names_are_the_same() -> None:
    """TC-REF-025: renaming every element is no difference.

    Example: `A` and `B` become `Engine` and `Wheel`.
    """
    # Given a model and a copy with other names
    one, other = (
        model(),
        model(("Engine", "Wheel"), "A").replace("declaredName=P", "declaredName=Q"),
    )

    # When they are compared
    result = graph.compare(one, other.replace("P::", "Q::"))

    # Then there is no difference, and the names that differ are listed
    assert result.equal
    assert result.differences == []
    assert "A -> Engine" in result.renames


def test_tc_ref_024_an_added_member_is_reported() -> None:
    """TC-REF-024: one more element is a difference.

    Example: a second `AttributeUsage` in the part usage.
    """
    # Given a model and a copy with one more member
    more = model(
        extra="          FeatureMembership\n            AttributeUsage declaredName=extra\n"
    )

    # When they are compared
    result = graph.compare(model(), more)

    # Then it is a difference that names the added element
    assert not result.equal
    assert any(line.startswith("+ AttributeUsage") for line in result.differences)


def test_tc_ref_024_a_changed_typing_target_is_reported() -> None:
    """TC-REF-024: the same shape with another target of a typing is a difference.

    Example: `x` is typed by `B` and not by `A`, and only `A` owns an attribute.
    """
    # Given a model and a copy whose usage is typed by the other definition
    # When they are compared
    result = graph.compare(model(typing="A"), model(typing="B"))

    # Then the difference is found although all kinds and counts are equal
    assert not result.equal


def test_tc_ref_024_a_changed_attribute_is_reported() -> None:
    """TC-REF-024: an attribute of an element is part of its label.

    Example: `isComposite=true` becomes `isComposite=false`.
    """
    # Given a copy with another value of an attribute
    # When they are compared
    result = graph.compare(
        model(), model().replace("isComposite=true", "isComposite=false")
    )

    # Then it is a difference
    assert not result.equal


def test_tc_ref_025_the_order_of_members_is_no_difference() -> None:
    """TC-REF-025: the two definitions in the other order give the same graph.

    Example: `B` before `A`.
    """
    # Given a copy with the two definitions swapped
    swapped = (
        "Namespace\n  OwningMembership\n    Package declaredName=P\n"
        "      OwningMembership\n        PartDefinition declaredName=B\n"
        "      OwningMembership\n        PartDefinition declaredName=A\n"
        "          FeatureMembership\n            AttributeUsage declaredName=mass\n"
        "      OwningMembership\n        PartUsage declaredName=x isComposite=true\n"
        "          FeatureMembership\n            FeatureTyping type->P::A\n"
    )

    # When they are compared
    result = graph.compare(model(), swapped)

    # Then they are the same
    assert result.equal


def test_tc_ref_023_a_listed_deviation_is_removed_and_counted() -> None:
    """TC-REF-023: an edit removes what it matches, and the count must be right.

    Example: the extra attribute is a deviation expected once.
    """
    # Given a copy with one more member and an edit for exactly that
    more = model(
        extra="          FeatureMembership\n            AttributeUsage declaredName=extra\n"
    )
    edit = {
        "deviation": "D-0",
        "op": "delete",
        "side": "translated",
        "kind": "AttributeUsage",
        "owner": "PartUsage",
    }

    # When they are compared with the edit
    result = graph.compare(model(), more, [edit])

    # Then they are the same and the edit matched once
    assert result.equal
    assert result.unmatched_edits == []


def test_tc_ref_023_a_listed_deviation_that_did_not_occur_is_reported() -> None:
    """TC-REF-023: an edit that matches another number of places than listed fails.

    Example: the edit expects one place and finds none.
    """
    # Given equal models and an edit that finds nothing
    edit = {
        "deviation": "D-0",
        "op": "delete",
        "side": "translated",
        "kind": "AttributeUsage",
        "owner": "PartUsage",
    }

    # When they are compared with the edit
    result = graph.compare(model(), model(), [edit])

    # Then the graphs are the same but the check is not passed
    assert not result.equal
    assert result.differences == []
    assert result.unmatched_edits and "matched 0" in result.unmatched_edits[0]


def test_tc_ref_023_a_definition_is_folded_into_its_usage() -> None:
    """TC-REF-023: the edit `inline` moves the members of a definition into its only usage.

    Example: `action def A { b }` and `action a : A` against `action a { b }`.
    """
    # Given an original with the members in the usage and a translation with a definition
    original = (
        "Namespace\n  OwningMembership\n    Package declaredName=P\n"
        "      OwningMembership\n        ActionUsage declaredName=a\n"
        "          FeatureMembership\n            ActionUsage declaredName=b\n"
    )
    translated = (
        "Namespace\n  OwningMembership\n    Package declaredName=P\n"
        "      OwningMembership\n        ActionDefinition declaredName=A\n"
        "          FeatureMembership\n            ActionUsage declaredName=b\n"
        "      OwningMembership\n        ActionUsage declaredName=a\n"
        "          FeatureMembership\n            FeatureTyping type->P::A\n"
    )
    edit = {
        "deviation": "D-7",
        "op": "inline",
        "side": "translated",
        "kind": "ActionDefinition",
    }

    # When they are compared, without and with the edit
    plain = graph.compare(original, translated)
    folded = graph.compare(original, translated, [edit])

    # Then they differ without the edit and are the same with it
    assert not plain.equal
    assert folded.equal


def connection(first: str, second: str) -> str:
    """A package whose connection has an end that is a chain of two elements."""
    return (
        "Namespace\n  OwningMembership\n    Package declaredName=P\n"
        f"      OwningMembership\n        PartDefinition declaredName={first}\n"
        f"          FeatureMembership\n            PortUsage declaredName={second}\n"
        "      OwningMembership\n        ConnectionUsage\n"
        f"          EndFeatureMembership position=1\n            ReferenceUsage chain->chain(P::{first}.P::{first}::{second})\n"
    )


def test_tc_ref_025_the_parts_of_a_chain_are_elements_and_not_names() -> None:
    """TC-REF-025: a reference to a chain of features is compared by its parts.

    Example: `chain(P::A.P::A::p)` and `chain(P::B.P::B::q)` are the same.
    """
    # Given two models whose connection ends name a chain of two elements with other names
    # When they are compared
    same = graph.compare(connection("A", "p"), connection("B", "q"))

    # Then they are the same
    assert same.equal


def test_tc_ref_023_the_result_names_what_each_edit_removed() -> None:
    """TC-REF-023: the review sees each accepted difference with its deviation.

    Example: `D-0: delete AttributeUsage on the translated side`.
    """
    # Given a copy with one more member and an edit for exactly that
    more = model(
        extra="          FeatureMembership\n            AttributeUsage declaredName=extra\n"
    )
    edit = {
        "deviation": "D-0",
        "op": "delete",
        "side": "translated",
        "kind": "AttributeUsage",
        "owner": "PartUsage",
    }

    # When they are compared with the edit
    result = graph.compare(model(), more, [edit])

    # Then the result lists the removed element with its deviation
    assert result.equal
    assert len(result.accepted) == 1
    assert result.accepted[0].startswith(
        "D-0: delete AttributeUsage on the translated side"
    )
