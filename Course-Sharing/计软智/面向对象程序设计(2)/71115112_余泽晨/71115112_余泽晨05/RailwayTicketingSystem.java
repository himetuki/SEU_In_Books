package multiThread;

/**
 * @author 83849
 * 模拟售票点卖票
 */
public class RailwayTicketingSystem implements Runnable{

	/**
	 * 记录已卖出的票数
	 */
	private  static Integer SoldTicket=0;
	
	/**
	 * 标记各个线程是否已输出告罄
	 */
	private static boolean[] sellout=new boolean[]{false,false,false,false,false,false,false,false,false,false}; 

	/* (non-Javadoc)
	 * @see java.lang.Runnable#run()
	 * 模拟卖票
	 */
	@Override
	public synchronized void run(){
		// TODO Auto-generated method stub
		
		//获取当前售票点的号数
		int n=Integer.parseInt(Thread.currentThread().getName().substring(3, Thread.currentThread().getName().length()))-1;
		
		//当卖出票数<200时,输出卖出票号;当卖出票数=200且未输出售罄,输出售罄;否则退出循环,结束线程
		while(true){
			
			if(SoldTicket<200){
				System.out.println(Thread.currentThread().getName()+" 正在售出火车票 No."+(++SoldTicket));
			}else if(!sellout[n]){
				System.out.println(Thread.currentThread().getName()+" 售罄");
				sellout[n]=true;
			}else{
				notifyAll();
				return;
			}

			//通知其他等待线程,当前线程进入等待状态
			try {
				notifyAll();
				wait();
			} catch (InterruptedException e) {
				// TODO Auto-generated catch block
				e.printStackTrace();
			}
		}
	}

	public static void main(String[] args){
		RailwayTicketingSystem railSystem=new RailwayTicketingSystem();
		
		//新建10个线程模拟10个售票点
		Thread thread1=new Thread(railSystem, "售票点1");
		Thread thread2=new Thread(railSystem, "售票点2");
		Thread thread3=new Thread(railSystem, "售票点3");
		Thread thread4=new Thread(railSystem, "售票点4");
		Thread thread5=new Thread(railSystem, "售票点5");
		Thread thread6=new Thread(railSystem, "售票点6");
		Thread thread7=new Thread(railSystem, "售票点7");
		Thread thread8=new Thread(railSystem, "售票点8");
		Thread thread9=new Thread(railSystem, "售票点9");
		Thread thread10=new Thread(railSystem, "售票点10");
		
		//启动10个线程
		thread1.start();
		thread2.start();
		thread3.start();
		thread4.start();
		thread5.start();
		thread6.start();
		thread7.start();
		thread8.start();
		thread9.start();
		thread10.start();
	}
}