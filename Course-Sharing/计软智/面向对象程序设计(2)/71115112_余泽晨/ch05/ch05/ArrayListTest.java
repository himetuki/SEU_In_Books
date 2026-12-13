package cn.edu.seu.cose.javacourse.ch05;

import java.util.ArrayList;
import java.util.Iterator;
import java.util.LinkedList;

public class ArrayListTest {
	public static void main(String[] args){
		LinkedList<String> list = new LinkedList<String>();
		list.add("Kobe");  //增加
		list.addFirst("Tmac");  //在首部增加
		list.addLast("Lebron");  //在尾部增加
		list.addLast("Paul"); //在尾部增加
		list.removeFirst(); //在首部删除
		list.removeLast(); //在尾部删除
		list.add(0, "Tmac"); //插入		
		System.out.println(list.toString());
		
	}
}
