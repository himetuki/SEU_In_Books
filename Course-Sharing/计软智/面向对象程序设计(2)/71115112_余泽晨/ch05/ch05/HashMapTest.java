package cn.edu.seu.cose.javacourse.ch05;

import java.util.Collection;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Map;
import java.util.Map.Entry;
import java.util.Set;

public class HashMapTest {

	public static void main(String[] args){
		HashMap<Integer, String> map = new HashMap<Integer, String>();
		map.put(71108501, "Tom"); //增加
		map.put(71108502, "Mike"); //增加
		map.put(71108503, "Peter"); //增加
		String name = map.get(71108502); //查找
		//map.remove(71108503);//删除
		Set<Integer> keySet = map.keySet(); //获取所有的key
		Collection<String> valueSet = map.values(); //获取所有的value
		Set<Entry<Integer, String>> entrySet = map.entrySet(); //获取所有的entry
		
		// 遍历Entry
		Iterator<Entry<Integer, String>> t = entrySet.iterator();
		while(t.hasNext()){
			Entry<Integer, String> e = t.next();
			System.out.print(e.getKey() + " ");
			System.out.println(e.getValue());
		}
		
		// 另一种遍历方式
		Iterator<Integer> it = map.keySet().iterator();
		while(it.hasNext()){
			Integer key = it.next();
			String value = map.get(key);
			System.out.println("Key:" + key + " Value:" + value);
		}		
	}
}
