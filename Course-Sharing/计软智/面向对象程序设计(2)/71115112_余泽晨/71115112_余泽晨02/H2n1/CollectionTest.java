package H2n1;

import java.util.ArrayList;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.Random;
import java.util.Vector;

/**
 * @author 83849
 *测试ArrayList,LinkedList,Vector的get,add,iterator,remove方法的性能差别
 */
/**
 * @author 83849
 *
 */
public class CollectionTest {
	private final int MAX_NUM=5000;
	private final int MAX_TIMES=20;
	private ArrayList<Integer> al=new ArrayList<Integer>();
	private LinkedList<Integer> ll=new LinkedList<Integer>();
	private Vector<Integer> vec=new Vector<Integer>();
	private Random random=new Random();

	/**
	 * 构造函数
	 */
	public CollectionTest() {
		// TODO Auto-generated constructor stub
	}

	/**
	 * 在ArrayList的中间插入1000个数
	 */
	void ALInsert(){
		for(int i=0;i<MAX_NUM;i++)
			al.add(al.size()/2,i);
	}

	/**
	 * 从ArrayList的头部移除所有元素
	 */
	void ALRemove(){
		while(al.size()>0)
			al.remove(0);	
	}

	/**
	 * 随机访问1000次ArrayList
	 */
	void ALGet(){
		for(int i=0;i<MAX_NUM;i++)
			al.get(random.nextInt(MAX_NUM));
	}

	/**
	 * 获取ArrayList的迭代器,迭代获取所有元素
	 */
	void ALIterator(){
		Iterator<Integer> it=al.listIterator();
		for(int i=0;i<MAX_NUM;i++)
			it.next();
	}

	/**
	 * 从ArrayList的头部移除所有元素
	 */
	void LLInsert(){
		for(int i=0;i<MAX_NUM;i++)
			ll.add(ll.size()/2,i);
	}

	/**
	 * 随机访问1000次LinkedList
	 */
	void LLRemove(){
		while(ll.size()>0)
			ll.remove(0);	
	}

	/**
	 * 随机访问1000次LinkedList
	 */
	void LLGet(){
		for(int i=0;i<MAX_NUM;i++)
			ll.get(random.nextInt(MAX_NUM));
	}

	/**
	 * 获取LinkedList的迭代器,迭代获取所有元素
	 */
	void LLIterator(){
		Iterator<Integer> it=ll.listIterator();
		for(int i=0;i<MAX_NUM;i++)
			it.next();
	}

	/**
	 * 在Vector的中间插入1000个数
	 */
	void VecInsert(){
		for(int i=0;i<MAX_NUM;i++)
			vec.add(vec.size()/2,i);
	}

	/**
	 * 从Vector的头部移除所有元素
	 */
	void VecRemove(){
		while(vec.size()>0)
			vec.remove(0);	
	}

	/**
	 * 随机访问1000次Vector
	 */
	void VecGet(){
		for(int i=0;i<MAX_NUM;i++)
			vec.get(random.nextInt(MAX_NUM));
	}

	/**
	 * 获取Vector的迭代器,迭代获取所有元素
	 */
	void VecIterator(){
		Iterator<Integer> it=vec.listIterator();
		for(int i=0;i<MAX_NUM;i++)
			it.next();
	}

	/**
	 * 计算ArrayList,LinkedList,Vector的add,get,iterator,remove的时间,并输出
	 */
	void run(){
		long[] t1=new long[12];
		long[] t2=new long[12];
		long[] t=new long[12];

		System.gc();
		t1[0]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			ALInsert();
		}
		t2[0]=System.currentTimeMillis();
		
		t1[1]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			LLInsert();
		}
		t2[1]=System.currentTimeMillis();
		
		t1[2]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			VecInsert();
		}
		t2[2]=System.currentTimeMillis();
		
		t1[3]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			ALIterator();
		}
		t2[3]=System.currentTimeMillis();
		
		t1[4]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			LLIterator();
		}
		t2[4]=System.currentTimeMillis();
		
		t1[5]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			VecIterator();
		}
		t2[5]=System.currentTimeMillis();
		
		t1[6]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			ALGet();
		}
		t2[6]=System.currentTimeMillis();
		
		t1[7]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			LLGet();
		}
		t2[7]=System.currentTimeMillis();
		
		t1[8]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			VecGet();
		}
		t2[8]=System.currentTimeMillis();
		
		t1[9]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			ALRemove();
		}
		t2[9]=System.currentTimeMillis();
		
		t1[10]=System.currentTimeMillis();
		for(int j=0;j<MAX_TIMES;j++){
			LLRemove();
		}
		t2[10]=System.currentTimeMillis();
				
		t1[11]=System.currentTimeMillis();
		for(int j=0;j<MAX_NUM;j++){
			VecRemove();
		}
		t2[11]=System.currentTimeMillis();
		
		for(int i=0;i<12;i++)
			t[i]=t2[i]-t1[i];

		System.out.println("         Al    LL    Vec");
		for(int i=0;i<4;i++){					
			switch (i) {
			case 0:
				System.out.print("insert:  ");
				break;
			case 1:
				System.out.print("iterator:");
				break;
			case 2:
				System.out.print("get:     ");
				break;
			case 3:
				System.out.print("remove:  ");
				break;
			default:
				break;
			}
			for(int j=0;j<3;j++){
				System.out.print(t[i*3+j]+"    ");
			}
			System.out.println("");
		}
}

/**
 * @param args
 */
public static void main(String args[]){
	CollectionTest tester = new CollectionTest();
	tester.run();
}

}
