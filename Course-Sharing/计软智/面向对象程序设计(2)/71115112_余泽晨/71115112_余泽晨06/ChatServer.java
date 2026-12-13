package net;

import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.awt.event.KeyAdapter;
import java.awt.event.KeyEvent;
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.net.ServerSocket;
import java.net.Socket;

/**
 * @author 83849
 * 聊天服务端
 */
public class ChatServer {

	/**
	 * 服务器
	 */
	ServerSocket server;

	/**
	 * 客户端套接字
	 */
	Socket socket;

	/**
	 * 输入流
	 */
	BufferedReader in;
		
	/**
	 * 输出流
	 */
	PrintWriter out;

	/**
	 * 端口号
	 */
	public static final int PORT=8088;

	/**
	 * 构造函数
	 */
	public ChatServer() {
		// TODO Auto-generated constructor stub
		
		//新建一个聊天窗口
		ChatUI ServerUI=new ChatUI();
		//设置标题
		ServerUI.frame.setTitle("Server");
		
		//设置发送快捷键    Enter键
		ServerUI.textField.addKeyListener(new KeyAdapter() {
			public void keyPressed(KeyEvent e){
				if(e.getKeyCode()==KeyEvent.VK_ENTER){
					String mes=ServerUI.textField.getText();
					
					//若文本框中文本非空,添加到聊天内容显示区域中,并将文本发送到客户端
					if(!mes.isEmpty())
					{
						ServerUI.updateText("Server:"+mes);		
						out.println(mes);
					}
				}
			}
		});
		
		//添加发送按钮的监听事件
		ServerUI.button.addActionListener(new ActionListener() {

			//若文本框中文本非空,添加到聊天内容显示区域中,并将文本发送到客户端
			@Override
			public void actionPerformed(ActionEvent arg0) {
				// TODO Auto-generated method stub
				String mes=ServerUI.textField.getText();
				if(!mes.isEmpty())
				{
					ServerUI.updateText("Server:"+mes);		
					out.println(mes);
				}
			}
		});
		
		
		
		try{
			//初始化
			server=new ServerSocket(PORT);		
			socket=server.accept();
			in=new BufferedReader(new InputStreamReader(this.socket.getInputStream()));
			out=new PrintWriter(new BufferedWriter(new OutputStreamWriter(socket.getOutputStream())),true);
			
			//读取客户端发送的文本,并将文本添加到聊天内容显示区域中
			while(true){
				String str=in.readLine();
				if(str!=null){
					ServerUI.updateText("Client:"+str);
					
					//若文本==bye(不区分大小写),退出循环
					if(str.toLowerCase().equals("bye")){
						break;
					}
				}
			}
		}catch(Exception e){
			e.printStackTrace();
		}finally{
			try {
				//关闭输入和输出流
				in.close();
				out.close();
				
				//关闭客户端的套接字
				socket.close();
				
				//关闭服务器
				server.close();
			} catch (IOException e) {
				// TODO Auto-generated catch block
				e.printStackTrace();
			}
		}
	}

	public static void main(String[] args){				
		ChatServer chatServer=new ChatServer();
	}
}
