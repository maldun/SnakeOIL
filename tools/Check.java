// SPDX-License-Identifier: LGPL-3.0-or-later
// Runs the OMG pilot implementation on SysML files (adopted from prototype round 03).
// Usage: java -cp <classes>:<pilot jar> Check <library dir> <file>...
import org.omg.sysml.interactive.*;
import java.nio.file.*;

public class Check {
    public static void main(String[] a) throws Exception {
        SysMLInteractive s = SysMLInteractive.createInstance();
        s.loadLibrary(a[0]);
        for (int i = 1; i < a.length; i++) {
            String text = Files.readString(Path.of(a[i]));
            SysMLInteractiveResult r = s.process(text);
            System.out.println("== " + a[i] + " -> " + (r.hasErrors() ? "REJECTED" : "ACCEPTED"));
            String f = r.formatIssues();
            if (f != null && !f.isBlank()) System.out.println(f);
            if (r.getException() != null) System.out.println(r.formatException());
        }
        System.exit(0);
    }
}
