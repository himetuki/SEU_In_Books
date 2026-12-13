package cn.edu.seu.cose.javacourse.ch07.textselection;

import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

/**将一个TextArea中选定的文字拷贝到另一个TextField中
 * @author Spark
 *
 */
public class TextSelectionFrame extends JFrame{
	
	/**构造方法
	 * 
	 */
	public TextSelectionFrame(){		
		TextSelectionPanel panel = new TextSelectionPanel();
		this.setTitle("Copy Selected Text");
		this.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
		this.add(panel);
		this.setSize(600,200);		
	}	
	
	public static void main(String[] args){
		TextSelectionFrame frame = new TextSelectionFrame();
		frame.setVisible(true);
	}
}
