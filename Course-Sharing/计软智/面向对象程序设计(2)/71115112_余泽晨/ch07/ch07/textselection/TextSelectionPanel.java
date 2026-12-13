package cn.edu.seu.cose.javacourse.ch07.textselection;

import java.awt.*;
import java.awt.event.*;

import javax.swing.*;
import javax.swing.plaf.basic.BasicBorders;
import javax.swing.plaf.metal.MetalBorders;

public class TextSelectionPanel extends JPanel{
	
	JTextArea textArea; //源输入框
	JTextField textField; //目标输出框
	JButton copyToButton; //拷贝按钮
	
	
	/**构造方法
	 * 
	 */
	public TextSelectionPanel(){
		this.setLayout(new FlowLayout());
		this.setName("inner panel");
		textArea = new JTextArea(5,20);
		textArea.setBorder(BasicBorders.getTextFieldBorder());
		//textArea.setBorder(BasicBorders.getTextFieldBorder());		
		textField = new JTextField(20);
		textField.setEditable(false);
		copyToButton = new JButton("CopyTO");
		copyToButton.addActionListener(new CopyActionListener());
		this.add(textArea);
		this.add(copyToButton);
		this.add(textField);
	}
	
	/**拷贝事件的监听器
	 * @author Spark
	 *
	 */
	private class CopyActionListener implements ActionListener{
		public void actionPerformed(ActionEvent event){
			//textField.setText("");
			String selected = textArea.getSelectedText();
			textField.setText(selected);
		}
	}
}
