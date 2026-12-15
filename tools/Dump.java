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
            + (e.getName() == null ? "" : " " + e.getName()) + ">";
    }

    // the body of a comment keeps the asterisks of its layout; they are not part of its words
    static String text(String attribute, String value) {
        if (attribute.equals("body"))
            value = value.replaceAll("(?m)^[ \\t]*\\*(?!/)[ \\t]?", " ");
        return value.replaceAll("\\s+", " ").trim();
    }

    static String dump(Element e, String indent) {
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
        List<String> children = new ArrayList<>();
        // connection ends, flow ends and parameters are positional: number them
        int ends = 0, parameters = 0;
        for (EObject c : e.eContents()) {
            if (!(c instanceof Element)) continue;
            String child = dump((Element) c, indent + "  ");
            int k = c instanceof EndFeatureMembership ? ++ends
                : c instanceof ParameterMembership ? ++parameters : 0;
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
