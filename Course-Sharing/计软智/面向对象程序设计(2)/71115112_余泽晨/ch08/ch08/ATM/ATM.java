package cn.edu.seu.cose.javacourse.ch08.ATM;

import java.io.Console;
import java.util.HashMap;
import java.util.Scanner;

public class ATM {

	//代表ATM机中的所有账户
	private HashMap<String,Account> accounts;
	
	//代表ATM中当前处于活跃状态的账户
	private Account currentAccount;
	
	//用于扫描用户的输入
	private Scanner scanner;
	
	/**
	 * 构造方法
	 */
	public ATM(){
		accounts = new HashMap<String,Account>();
		currentAccount = null;
		scanner = new Scanner(System.in);
	}
	
	/**在ATM机中根据用户提供的ID创建一个新的账户
	 * @param id
	 */
	private void createAccount(String id){
		currentAccount = new Account(id);
		accounts.put(id, currentAccount);		
	}
	
	/**根据用户提供的ID来切换ATM机中当前的账户
	 * @param id
	 * @return
	 */
	private Account getAccount(String id){
		return accounts.get(id);
	}
	
	/**ATM的运行程序
	 * 
	 */
	private void run(){
		System.out.println("*** ATM started.");
		while(true){
			if(accounts.isEmpty()){
				run_createNewAccount();//运行创建新账户的操作
			}else{
				while(true){
					int option = 1;
					System.out.println("Please select: 1-select account 2-exit");
					String optionString = scanner.nextLine();
					option = Integer.parseInt(optionString);
					switch(option){
					//如果用户选择1，则运行选择用户的操作，并进一步运行管理账户的操作
					case 1: run_selectAccount();run_accountOperation();break;
					//如果用户选择2，则退出ATM
					case 2: return;
					}					
				}						
			}		
		}		
	}
	
	/**提示用户创建一个新的账户
	 * @param 
	 */
	private void run_createNewAccount(){
		System.out.println("*** Please create the first account.");
		System.out.println("*** Input the new account id:");
		String id = scanner.nextLine();
		createAccount(id);
		System.out.println("*** Successfully created an account.");
	}
	
	/**一直循环，直到用户输入了一个存在的账户ID
	 * @param 
	 */
	private void run_selectAccount(){
		while(true){
			System.out.println("*** Please enter your account ID:");
			String id = scanner.nextLine();
			Account account = getAccount(id);
			if(account==null){
				System.out.println("Wrong account ID!");
			}else{
				currentAccount = account;
				return;
			}
		}		
	}
	
	/**一直循环，直到用户选择了某个对账户的操作
	 * 
	 */
	private void run_accountOperation(){
		
		while(true){
			System.out.println("*** Please choose: " +
				"1-withdrawal 2-deposit 3-inquiry 4-exit ");
			String operation = scanner.nextLine();
			
			int o = Integer.parseInt(operation);
			
			
			
			switch(o){
			case 1: run_withdrawal();break;
			case 2: run_deposit();break;
			case 3: run_inquiry();break;
			case 4: return;
			}			
		}		
	}

	/**
	 * 查询操作
	 */
	private void run_inquiry() {
		System.out.println("*** Inquiry " + currentAccount.getID());
		System.out.println("*** Total balance: " + currentAccount.getBalance());		
	}

	/**
	 * 存款操作
	 */
	private void run_deposit() {
		System.out.println("*** Making deposit to " + currentAccount.getID());
		System.out.println("*** Please enter amount:");
		String amountString = scanner.nextLine();
		double amount = Double.parseDouble(amountString);
		currentAccount.deposit(amount);		
	}

	/**
	 * 取款操作
	 */
	private void run_withdrawal() {
		System.out.println("*** Making withdrawal from " + currentAccount.getID());
		System.out.println("*** Please enter amount:");
		String amountString = scanner.nextLine();
		double amount = Double.parseDouble(amountString);
		currentAccount.withdrawal(amount);		
	}
	
	public static void main(String[] args){
		ATM atm = new ATM();
		atm.run();
	}
}
