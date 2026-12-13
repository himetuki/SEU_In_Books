package cn.edu.seu.cose.javacourse.ch11;

import java.io.*;
import java.net.*;

public class ClientDemo1 {

	public static void main(String[] args)
			throws Exception {
		Socket socket = new Socket("localhost", 8088);
		System.out.println(socket.getLocalPort());
		BufferedReader in = new BufferedReader(
				new InputStreamReader(socket
						.getInputStream()));
		PrintWriter out = new PrintWriter(
				new BufferedWriter(new OutputStreamWriter(
						socket.getOutputStream())),true);
		out.println("你好");
		System.out.println("我: 你好");
		System.out.println("服务器: " + in.readLine());
		Thread.sleep(1000);
		out.println("今天星期几？");
		System.out.println("我: 今天星期几？");
		System.out.println("服务器: " + in.readLine());
		socket.close();
	}
}
