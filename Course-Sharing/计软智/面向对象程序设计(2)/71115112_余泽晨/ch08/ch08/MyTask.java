package cn.edu.seu.cose.javacourse.ch08;

public class MyTask implements Runnable {

	public void run() {
		while (true) {
			System.out.println(Thread.currentThread()
					.getName() + " is doing MyTask");
			try{
				Thread.sleep(1000);
			}catch(Exception e){
				e.printStackTrace();
			}
		}
	}

	public static void main(String[] args) {
		Thread thread1 = new Thread(new MyTask(),"Thread1");
		thread1.start();
	}
}
