package H1n2;

import java.io.*;
import java.util.InputMismatchException;
import java.util.Scanner;

/**
 * A class creating or opening a file,writing and reading it.
 * 
 * @author 83849
 *
 */
public class FileTester {

	File file;
	BufferedWriter writer;
	BufferedReader reader;
	Scanner scan;

	/**
	 * 构造函数.
	 * @param file
	 * @throws IOException
	 * if an error occured
	 */
	FileTester(File file) throws IOException{
		this.file=file;
		scan=new Scanner(System.in);	
	}

	/**
	 * 创建文件.
	 * @param file
	 * @return true表示文件不存在,false表示文件已存在
	 * @throws IOException
	 * if an error occured
	 */
	public boolean create(File file) throws IOException{		
		if(!(file.exists()&&file.isFile()))
		{			
			file.createNewFile();
			return true;			
		}			
		return false;
	}

	/**
	 * 按一定格式将数据写入文件.
	 * @param number 学号
	 * @param name 姓名
	 * @param grade 分数
	 * @throws IOException
	 * if an error occured
	 */
	public void mywrite(long number,String name,double grade) throws IOException{
		writer=new BufferedWriter(new FileWriter(file,true));
		String str=number+"\t"+name+"\t\t"+grade+"\r\n";		
		writer.write(str);
		writer.close();
	}

	/**
	 * @throws IOException
	 * if an error occured
	 */
	public void myread() throws IOException{
		reader=new BufferedReader(new FileReader(file));
		String line=null;
		while((line=reader.readLine())!=null)
		{
			System.out.println(line);
		}
		reader.close();
	}

	/**
	 * 将输入的数据写入文件.
	 * @throws IOException
	 * if an error occured
	 */
	public void appendwrite() throws IOException{
		while(true)
		{
			System.out.println("请输入新的记录(以-1结束):学号");
			long number=0;
			while(true){
				try{
					number=scan.nextLong();
					scan.nextLine();
					break;
				}catch(InputMismatchException e){
					scan.nextLine();
					System.out.println("输入的数据类型不符合,请重新输入学号:");
				}
			}
			if(number==-1)
				return;
			System.out.println("请输入姓名:");
			String name=scan.nextLine();
			if(name.equals("-1"))
				return;
			System.out.println("请输入成绩:");
			double grade=0;	
			while(true){
				try{
					grade=scan.nextDouble();
					scan.nextLine();
					break;
				}catch(InputMismatchException e){
					scan.nextLine();
					System.out.println("输入的数据类型不符合,请重新输入分数:");
				}
			}
			if(grade==-1)
				return;
			System.out.println("记录添加成功");
			mywrite(number,name,grade);
		}
	}

	/**
	 * @param args
	 */
	public static void main(String args[]){
		File file=new File("D:/TestFile.txt");				
		try{
			FileTester tester=new FileTester(file);
			if(tester.create(file)) {
				tester.writer=new BufferedWriter(new FileWriter(file,true));
				tester.writer.write("学号\t\t姓名\t\t成绩\r\n");
				tester.writer.close();
				tester.mywrite(71108501, "张三", 80.0);
				tester.mywrite(71108502, "李四", 79.5);
				tester.mywrite(71108503, "王五", 91.0);
				tester.mywrite(71108504, "赵六", 60.0);
				tester.mywrite(71108505, "宋七", 18.6);
			}
			tester.myread();		
			tester.appendwrite();
			tester.myread();	
		}catch(IOException e){
			e.printStackTrace();
		}catch(Exception e){
			e.printStackTrace();
		}
	}
}
