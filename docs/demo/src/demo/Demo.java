package demo;

import java.util.List;

/**
 * Nord Recharged theme preview.
 */
public class Demo {
    private static final String THEME = "Nord Recharged";
    private final List<String> features;

    public Demo(List<String> features) {
        this.features = features;
    }

    @Override
    public String toString() {
        return "Demo{" + THEME + ", " + features + '}';
    }

    public static void main(String[] args) {
        var demo = new Demo(List.of("contrast", "languages", "UI"));
        // Print the theme features
        System.out.println(demo);
        for (int i = 0; i < 3; i++) {
            System.out.println("Feature " + (i + 1));
        }
    }
}
