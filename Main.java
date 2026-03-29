import javax.swing.*;
import java.awt.*;
import java.io.BufferedReader;
import java.io.FileReader;

public class Main {
    public static void main(String[] args) {
        JFrame frame = new JFrame("Crowd Counter");
        JLabel label = new JLabel("People: 0", SwingConstants.CENTER);

        label.setFont(new Font("Arial", Font.BOLD, 30));

        frame.add(label);
        frame.setSize(300, 200);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setVisible(true);

        try {
            while (true) {
                BufferedReader br = new BufferedReader(new FileReader("count.txt"));
                String count = br.readLine();
                br.close();

                label.setText("People: " + count);

                Thread.sleep(1000);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}