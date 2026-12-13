package cn.edu.seu.cose.javacourse.ch11.multiclient;

import java.io.*;
import java.net.*;

public class ServerThread extends Thread{
	Socket socket;
	BufferedReader in;
	PrintWriter out;
	
	public ServerThread(Socket socket) throws IOException{
		ServerDaemon.CURRENT_THREADS++;
		this.socket = socket;
		in = new BufferedReader(
				new InputStreamReader(this.socket.getInputStream()));
		out = new PrintWriter(new BufferedWriter(
				new OutputStreamWriter(this.socket.getOutputStream())), true);
	}
	
	public void run(){
		try{
			while(true){				
				String str = in.readLine();
				if(str!=null){
					if(str.equals("bye")){
						System.out.println(str + "said bye");
						break;
					}else{
						String greeting = "Hello " + str + ", I am Server.";
						out.println(greeting);
					}				
				}
			}
		}catch(Exception e){
			e.printStackTrace();
		}finally{			
			ServerDaemon.CURRENT_THREADS--;
			try{
				socket.close();
			}catch(Exception e){
				e.printStackTrace();
			}		
		}
	}
}
