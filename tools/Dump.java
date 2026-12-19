// SPDX-License-Identifier: MPL-2.0
// Writes the resolved model of SysML files as a sorted tree, so that two files can be
// compared without regard to order and layout (tools/model_compare.py).
// Usage: java -cp <classes>:<pilot jar> Dump <library dir> <in.sysml> <out.model>...
import org.omg.sysml.interactive.*;
import org.eclipse.emf.ecore.*;
import org.omg.sysml.lang.sysml.*;
import java.nio.file.*;
import java.util.*;

public class Dump {
    static String name(Element e) {
        if (e == null) return "?";
        if (e instanceof Feature && !((Feature) e).getChainingFeature().isEmpty()) {
            List<String> parts = new ArrayList<>();
            for (Feature f : ((Feature) e).getChainingFeature()) parts.add(name(f));
            return "chain(" + String.join(".", parts) + ")";
        }
        String q = e.getQualifiedName();
        if (q != null) return q;
        Element owner = e.getOwner();
        return (owner == null ? "" : name(owner) + "::") + "<" + e.eClass().getName()
            + (e.getName() == null ? "" : " " + e.getName()) + " " + signature(e) + ">";
    }

    // What an unnamed element is, without its references: its class, values and contents.
    // It names the element, so that two unnamed elements of one owner are told apart.
    static String signature(Element e) {
        StringBuilder text = new StringBuilder(e.eClass().getName());
        for (EAttribute a : e.eClass().getEAllAttributes()) {
            if (a.isDerived() || a.isTransient() || a.getName().equals("elementId")
                    || a.getName().equals("aliasIds") || !e.eIsSet(a)) continue;
            text.append(' ').append(a.getName()).append('=').append(e.eGet(a));
        }
        List<String> inner = new ArrayList<>();
        for (EObject c : e.eContents())
            if (c instanceof Element) inner.add(signature((Element) c));
        Collections.sort(inner);
        return Integer.toHexString((text + "{" + String.join(",", inner) + "}").hashCode());
    }

    // The bound of a multiplicity as a number or `*`, or null if it is an expression.
    static String bound(EObject membership) {
        for (EObject c : membership.eContents()) {
            if (c instanceof LiteralInteger) return String.valueOf(((LiteralInteger) c).getValue());
            if (c instanceof LiteralInfinity) return "*";
        }
        return null;
    }

    // `[1]` is `[1..1]` and `[*]` is `[0..*]`; the bounds stay in their order.
    static String range(Element e) {
        List<String> bounds = new ArrayList<>();
        for (EObject m : e.eContents()) {
            String b = bound(m);
            if (b == null) return null;
            bounds.add(b);
        }
        if (bounds.size() == 1) bounds.add(0, bounds.get(0).equals("*") ? "0" : bounds.get(0));
        return bounds.size() == 2 ? "MultiplicityRange lower=" + bounds.get(0)
            + " upper=" + bounds.get(1) : null;
    }

    // Values are compared as they are. Of a comment body only the layout is dropped: the
    // asterisks and indents, and where a paragraph is wrapped; paragraphs stay apart.
    static String text(String attribute, String value) {
        if (attribute.equals("body")) {
            List<String> paragraphs = new ArrayList<>();
            StringBuilder paragraph = new StringBuilder();
            for (String line : (value + "\n\n").split("\n", -1)) {
                String words = line.replaceFirst("^[ \\t]*(\\*(?!/))?[ \\t]?", "").stripTrailing();
                if (words.isEmpty()) {
                    if (paragraph.length() > 0) paragraphs.add(paragraph.toString());
                    paragraph.setLength(0);
                } else {
                    if (paragraph.length() > 0) paragraph.append(' ');
                    paragraph.append(words);
                }
            }
            value = String.join("\n\n", paragraphs);
        }
        return value.replace("\\", "\\\\").replace("\r", "\\r").replace("\n", "\\n");
    }

    static String dump(Element e, String indent) {
        if (e instanceof MultiplicityRange) {
            String simple = range(e);
            if (simple != null) return indent + simple + "\n";
        }
        StringBuilder head = new StringBuilder(e.eClass().getName());
        for (EAttribute a : e.eClass().getEAllAttributes()) {
            if (a.isDerived() || a.isTransient() || a.getName().equals("elementId")
                    || a.getName().equals("aliasIds") || !e.eIsSet(a)) continue;
            head.append(' ').append(a.getName()).append('=')
                .append(text(a.getName(), String.valueOf(e.eGet(a))));
        }
        for (EReference r : e.eClass().getEAllReferences()) {
            if (r.isContainment() || r.isContainer() || r.isDerived() || r.isTransient()
                    || !e.eIsSet(r)) continue;
            Object v = e.eGet(r);
            List<?> all = v instanceof List ? (List<?>) v : List.of(v);
            for (Object o : all)
                if (o instanceof Element && ((Element) o).eContainer() != e
                        && o != e.eContainer())
                    head.append(' ').append(r.getName()).append("->").append(name((Element) o));
        }
        if (e instanceof Connector) {
            // a succession without ends takes them from the members around it
            Connector c = (Connector) e;
            if (c.getSourceFeature() != null)
                head.append(" source->").append(name(c.getSourceFeature()));
            for (Feature t : c.getTargetFeature()) head.append(" target->").append(name(t));
        }
        List<String> children = new ArrayList<>();
        // connection ends, flow ends and parameters are positional: number them
        int ends = 0, parameters = 0, bounds = 0;
        boolean behavior = e instanceof Behavior || e instanceof Step;
        for (EObject c : e.eContents()) {
            if (!(c instanceof Element)) continue;
            String child = dump((Element) c, indent + "  ");
            boolean directed = behavior && c instanceof FeatureMembership
                && ((FeatureMembership) c).getOwnedMemberFeature().getDirection() != null;
            int k = e instanceof MultiplicityRange ? ++bounds
                : c instanceof EndFeatureMembership ? ++ends
                : c instanceof ParameterMembership || directed ? ++parameters : 0;
            if (k > 0) child = child.replaceFirst("\n", " position=" + k + "\n");
            children.add(child);
        }
        Collections.sort(children);
        return indent + head + "\n" + String.join("", children);
    }

    public static void main(String[] a) throws Exception {
        for (int i = 1; i < a.length; i += 2) {
            SysMLInteractive s = SysMLInteractive.createInstance();
            s.loadLibrary(a[0]);
            SysMLInteractiveResult r = s.process(Files.readString(Path.of(a[i])));
            if (r.hasErrors()) throw new IllegalStateException(a[i] + ": " + r.formatIssues());
            Files.writeString(Path.of(a[i + 1]), dump((Element) r.getRootElement(), ""));
            System.out.println(a[i + 1]);
        }
        System.exit(0);
    }
}
