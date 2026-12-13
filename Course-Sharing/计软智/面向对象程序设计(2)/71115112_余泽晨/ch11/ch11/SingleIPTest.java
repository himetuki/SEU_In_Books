package cn.edu.seu.cose.javacourse.ch11;

import java.net.InetAddress;
import java.net.UnknownHostException;

public class SingleIPTest {
	
	
	
	public void getIP(){
		
		try{
			//得到InetAddress
			InetAddress iAddress = InetAddress.getLocalHost();
			//获得本机IP
			String localIP = iAddress.getHostAddress().toString();
			//获得本机名称
			String hostName=iAddress.getHostName().toString();
			System.out.println("您的IP为: " + localIP);
			System.out.println("您的主机名为: " + hostName);
		}catch(UnknownHostException e){
			e.printStackTrace();
		}catch(Exception e){
			e.printStackTrace();
		}
	}
	
	public static void main(String[] args){
		SingleIPTest test = new SingleIPTest();
		test.getIP();
	}

}
