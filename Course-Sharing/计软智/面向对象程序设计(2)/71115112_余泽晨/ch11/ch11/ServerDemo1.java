package cn.edu.seu.cose.javacourse.ch11;

import java.io.*;
import java.net.*;

public class ServerDemo1 {

	public static void main(String[] args) throws IOException {
		ServerSocket server = new ServerSocket(8088);
		System.out.println("服务器已经启动.");
		Socket socket = server.accept();
		try{			
			BufferedReader in = new BufferedReader(
				new InputStreamReader(socket.getInputStream()));
			PrintWriter out = new PrintWriter(
				new BufferedWriter(new OutputStreamWriter(socket.getOutputStream())),true);
			while(true){
				String str = in.readLine();
				if (str!=null && str.equals("你好")) out.println("你好，我是服务器");
				else out.println("听不懂");
			}
		}catch(Exception e){
			e.printStackTrace();		
		}finally{
			socket.close();
			server.close();
		}
	}
}
