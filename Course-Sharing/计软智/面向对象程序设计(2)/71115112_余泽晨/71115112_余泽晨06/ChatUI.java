package net;

import java.awt.BorderLayout;
import java.awt.FlowLayout;
import java.awt.Font;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;
import javax.swing.JTextField;
import javax.swing.UIManager;

/**
 * @author 83849
 * 聊天界面
 */
public class ChatUI {

	/**
	 * 整个界面的框架
	 */
	public JFrame frame;
		
	/**
	 * 聊天内容显示区域
	 */
	public JTextArea textArea;
	
	/**
	 * 文本输入框
	 */
	public JTextField textField;
	
	/**
	 * 发送按钮
	 */
	public JButton button;

	/**
	 * 构造函数,完成对界面的初始化和设置
	 */
	public ChatUI(){
		try {		
			//使用javax.swing中自带的皮肤
			UIManager.setLookAndFeel("com.sun.java.swing.plaf.nimbus.NimbusLookAndFeel");
		}catch (Exception e)
		{
			e.printStackTrace();    
		}

		Font font=new Font("宋体", Font.PLAIN, 20);
		
		//初始化
		frame = new JFrame();
		button = new JButton("send");
		textArea = new JTextArea();
		textField = new JTextField(40);
		
		//整体采用边界布局
		frame.getContentPane().setLayout(new BorderLayout());
		//窗体大小不可更改
		frame.setResizable(false);
		
		//设置聊天内容显示区域
		//自动换行
		textArea.setLineWrap(true);
		//换行不断字
		textArea.setWrapStyleWord(true);
		//不可编辑
		textArea.setEditable(false);
		//设置字体
		textArea.setFont(font);
		
		//给聊天内容显示区域设置竖直滚动条
		JScrollPane scorallPane=new JScrollPane(textArea);
		scorallPane.setHorizontalScrollBarPolicy(JScrollPane.HORIZONTAL_SCROLLBAR_NEVER);
		scorallPane.setVerticalScrollBarPolicy(JScrollPane.VERTICAL_SCROLLBAR_AS_NEEDED);

		//设置文本输入框
		//设置文本输入框大小
		textField.setSize(40, 25);
		//设置字体
		textField.setFont(font);
		
		//文本框和发送按钮采用流式布局
		JPanel panel = new JPanel();	
		panel.setLayout(new FlowLayout());				
		panel.add(textField);
		panel.add(button);
		
		
		frame.add(scorallPane, BorderLayout.CENTER);
		frame.add(panel, BorderLayout.SOUTH);
		frame.setSize(500, 350);
		frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
		frame.setVisible(true);
	}

	/**
	 * @param mes 需要显示的文本
	 */
	public void updateText(String mes){
		//在聊天内容显示区域的新行显示文本
		textArea.append(mes+"\n");
		
		//自动滚动到最后一行
		textArea.setCaretPosition(textArea.getText().length());
		
		//清空文本输入框
		textField.setText(null);
	}

}
