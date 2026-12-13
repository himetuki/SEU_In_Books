package cn.edu.seu.cose.javacourse.ch08.ATM;

import java.io.Console;
import java.util.HashMap;

/**
 * @author Spark
 *
 */
public class Account {
	
	//账户id
	private String id;
	
	//账户本金
	private double principal;
	
	//账户利息
	private double interest;

	//用于记录账号的创建时间点
	private final long createdTimepoint;

	
	{
		long time = System.currentTimeMillis();
		createdTimepoint = time;		
	}
	
	/**构造方法
	 * @param id
	 */
	public Account(String id){
		this.id = id;
		this.principal = 0.0;
		this.interest = 0;
	}
	
	/**获得账户ID
	 * @return
	 */
	public String getID(){
		return this.id;
	}
	
	
	/**
	 * @return 返回的 余额=本金+利息
	 */
	public double getBalance(){
		return principal + interest;
	}
	
	/**取款
	 * @param amount
	 * @return
	 */
	public boolean withdrawal(double amount){
		// 首先计算余额=本金+利息
		double balance = getBalance(); 
		//判断如果取款数额小于等于余额，则可以从本金中取款，注意，本金可以变为负值，但是余额必须为正值
		if(amount <= balance){
			principal -= amount;
			System.out.println("Successfully withdrawal " 
					+ amount + " from " + this.getID() + ".");
			return true;
		}else{
			System.out.println("No enough money in " + this.getID() + "!");
			return false;
		}
	}
	
	/**
	 * @param amount
	 * @return
	 */
	public boolean deposit(double amount){
		principal += amount;
		System.out.println("Successfully deposit " 
				+ amount + " to " + this.getID() + ".");
		return true;
	}	
	
	/**
	 * Getters and Setters
	 */
	public double getPrincipal() {
		return principal;
	}

	public void setPrincipal(double principal) {
		this.principal = principal;
	}

	public double getInterest() {
		return interest;
	}

	public void setInterest(double interest) {
		this.interest = interest;
	}
}
