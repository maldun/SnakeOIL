// Throwaway: loads SysML files, then evaluates each line of the last argument (target | expression) with the pilot.
import java.nio.file.*;
import org.omg.sysml.interactive.*;

public class Eval {
  public static void main(String[] a) throws Exception {
    SysMLInteractive s = SysMLInteractive.createInstance();
    s.loadLibrary(a[0]);
    for (int i = 1; i < a.length - 1; i++) {
      SysMLInteractiveResult r = s.process(Files.readString(Path.of(a[i])));
      System.out.println("== " + a[i] + (r.hasErrors() ? " REJECTED" : " ACCEPTED"));
      if (r.formatIssues() != null) System.out.println(r.formatIssues());
      if (r.getException() != null) System.out.println(r.formatException());
    }
    for (String line : Files.readAllLines(Path.of(a[a.length - 1]))) {
      String[] p = line.split("\\|", 2);
      if (p.length < 2) continue;
      System.out.println(line + " => " + s.eval(p[1].trim(), p[0].trim()).strip().replace("\n", " ; "));
    }
    System.exit(0);
  }
}
