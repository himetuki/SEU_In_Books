package H2n2;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.text.DecimalFormat;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Random;
import java.util.Set;


/**
 * @author 83849
 * 学生列表类
 * 
 * 静态数据成员
 * int[] studentNumber 不重复的随机学号数组
 * String[] surname 部分常用姓氏
 * char[] boyname 男生名字部分常用字
 * char[] girlname 女生名字部分常用字
 * Random random 随机数发生器
 * DecimalFormat dformat 规定数字保留一位小数
 * 
 * 其他数据成员
 * HashMap<Integer,Student> students 学生列表
 * int count 未被使用的学号个数
 */
public class StudentList {

	/**
	 * 
	 */
	HashMap<Integer,Student> students=new HashMap<Integer,Student>();
	static int[] studentNumber=new int [1005];
	static String[] surname={"赵","钱","孙","李","周","吴","郑","王","冯","陈","褚","卫","蒋","沈","韩","杨","朱","秦","尤","许",  
			"何","吕","施","张","孔","曹","严","华","金","魏","陶","姜","戚","谢","邹","喻","柏","水","窦","章","云","苏","潘","葛","奚","范","彭","郎",  
			"鲁","韦","昌","马","苗","凤","花","方","俞","任","袁","柳","鲍","史","唐","费","廉","岑","薛","雷","贺","倪","汤","滕","殷",  
			"罗","毕","郝","邬","安","常","乐","于","时","傅","皮","卞","齐","康","伍","余","元","卜","顾","孟","平","黄","和",  
			"穆","萧","尹","姚","邵","湛","汪","祁","毛","禹","狄","米","贝","明","臧","计","伏","成","戴","谈","宋","茅","庞","熊","纪","舒",  
			"屈","项","祝","董","梁","杜","阮","蓝","闵","席","季","麻","强","贾","路","娄","危","江","童","颜","郭","梅","盛","林","刁","钟",  
			"徐","邱","骆","高","夏","蔡","田","樊","胡","凌","霍","虞","万","支","柯","昝","管","卢","莫","经","房","裘","缪","干","解","应",  
			"宗","丁","宣","贲","邓","郁","单","杭","洪","包","诸","左","石","崔","吉","钮","龚","程","嵇","邢","滑","裴","陆","荣","翁","荀",  
			"羊","于","惠","甄","曲","家","封","芮","羿","储","靳","汲","邴","糜","松","井","段","富","巫","乌","焦","巴","弓","牧","隗","山",  
			"谷","车","侯","宓","蓬","全","郗","班","仰","秋","仲","伊","宫","宁","仇","栾","暴","甘","钭","厉","戎","祖","武","符","刘","景",  
			"詹","束","龙","叶","幸","司","韶","郜","黎","蓟","溥","印","宿","白","怀","蒲","邰","从","鄂","索","咸","籍","赖","卓","蔺","屠",  
			"蒙","池","乔","阴","郁","胥","能","苍","双","闻","莘","党","翟","谭","贡","劳","逄","姬","申","扶","堵","冉","宰","郦","雍","却",  
			"桑","桂","濮","牛","寿","通","边","扈","燕","冀","浦","尚","农","温","别","庄","晏","柴","瞿","阎","充","慕","连","茹","习",  
			"艾","容","向","古","易","慎","戈","廖","庾","步","都","耿","满","弘","匡","国","文","寇","广","禄",  
			"阙","东","欧","越","隆","师","巩","厍","聂","晁","勾","敖","融","冷","訾","辛","阚","那","简", 
			"曾","沙","关","蒯","相","查","后","荆","红","游","竺",  
			"督","岳","帅","况","有","琴","归","海","晋","楚","闫","法","汝","鄢","涂","钦","商","牟","佘","佴","伯","赏","墨",  
			"哈","谯","篁","年","阳","佟","言","福","南","火","铁","迟","漆","官","冼","展","檀","敬","舜","楼",  
			"胶","随","高","皋","原","种","麦","亓","辜","司马","上官","欧阳","夏侯","诸葛","闻人","东方","赫连","皇甫","尉迟","澹台","太叔","申屠","公孙","轩辕","令狐","钟离","宇文","长孙","慕容","司徒","司空","独孤","南郭","北宫","王孙"};
	
	static char[] boyName="伟刚勇毅俊峰强军平保东文辉力明永健世广志义兴良海山仁波宁贵福生龙元全国胜学祥才发武新利清飞彬富顺信子杰涛昌成康星光天达安岩中茂进林有坚和彪博诚先敬震振壮会思群豪心邦承乐绍功松善厚庆磊民友裕河哲江超浩亮政谦亨奇固之轮翰朗伯宏言若鸣朋斌梁栋维启克伦翔旭鹏泽晨辰士以建家致树炎德行时泰盛雄琛钧冠策腾楠榕风航弘".toCharArray();
	
	static char[] girlName="秀娟英华慧巧美娜静淑惠珠翠雅芝玉萍红娥玲芬芳燕彩春菊兰凤洁梅琳素云莲真环雪荣爱妹霞香月莺媛艳瑞凡佳嘉琼勤珍贞莉桂娣叶璧璐娅琦晶妍茜秋珊莎锦黛青倩婷姣婉娴瑾颖露瑶怡婵雁蓓纨仪荷丹蓉眉君琴蕊薇菁梦岚苑婕馨瑗琰韵融园艺咏卿聪澜纯毓悦昭冰爽琬茗羽希宁欣飘育滢馥筠柔竹霭凝晓欢霄枫芸菲寒伊亚宜可姬舒影荔枝思丽".toCharArray();
	
	static Random random=new Random();
	
	static DecimalFormat dformat=new DecimalFormat("#0.0");
	
	int count=1000;

	/**
	 * 构造函数
	 */
	public StudentList(){
		
	}
	
	/**
	 * 往students学生列表中添加新的键值对
	 */
	public void AddNewStudent(){
		students.put(GetRandomStudentNumber(), new Student(GetRandomName(), GetRandomGrade()));
	}

	/**
	 * 将5个学生的信息写入内存
	 */
	private void WriteToMemery(){
		students.put(71108501, new Student("张三",80.0));
		students.put(71108502, new Student("李四",79.5));
		students.put(71108503, new Student("王五",91.0));
		students.put(71108504, new Student("赵六",60.0));
		students.put(71108505, new Student("宋七",18.6));
		studentNumber[1004]=71108501;
		studentNumber[1003]=71108502;
		studentNumber[1002]=71108503;
		studentNumber[1001]=71108504;
		studentNumber[1000]=71108505;		
	}

	/**
	 * 生成随机学号数组
	 */
	private void Init(){
		studentNumber[0]=71108505+random.nextInt(10)+1;
		for(int i=1;i<1000;i++){
			studentNumber[i]=studentNumber[i-1]+random.nextInt(10)+1;
		}
	}

	/**
	 * 生成一个大小在0~(count-1)之间的随机数,返回studentNumber学号数组中下标为该随机数的数
	 * 若随机数小于(count-1),将学号数组中下标为此随机数的数与下标为(count-1)的数交换值
	 * 
	 * @return temp 随机学号
	 */
	public int GetRandomStudentNumber(){
		int k=random.nextInt(1000)%count;
		int temp=studentNumber[k];
		if(k<count-1){
			studentNumber[k]=studentNumber[count-1];
			studentNumber[count-1]=temp;
		}
		count--;
		return temp;
	}

	/**
	 * 随机生成一个长度为2-4的姓名
	 * @return name 随机姓名
	 */
	public String GetRandomName(){
		String name=surname[random.nextInt(surname.length)];
		int n=random.nextInt(2)+1;
		if(random.nextBoolean())
			for(int i=0;i<n;i++)
				name+=boyName[random.nextInt(boyName.length)];
		else
			for(int i=0;i<n;i++)
				name+=girlName[random.nextInt(girlName.length)];
		return name;
	}
	
	/**
	 * 生成随机分数
	 * 20%概率成绩<60;
	 * 20%概率60-70;
	 * 30%概率70-80;
	 * 20%概率80-90;
	 * 10%概率90-100;
	 * 
	 * @return grade 随机成绩
	 */
	public double GetRandomGrade(){
		double rate=random.nextDouble();
		double grade=Double.valueOf(dformat.format(random.nextDouble()));
		
		if(rate<0.2){
			grade+=random.nextInt(60);
			return grade;
		}
		
		grade+=random.nextInt(10);
		
		if(rate<0.4)
			grade+=60;
		else if(rate<0.7)
			grade+=70;
		else if(rate<0.9)
			grade+=80;
		else
			grade+=90;
		return grade;
	}
	
	/**
	 * 调用WriteToMemery()方法和Init()方法,Save()方法
	 * 增加1000个学生到students中,并打印所有学生信息
	 */
	public void run(){
		WriteToMemery();
		Init();
		for(int i=0;i<1000;i++)
		{
			AddNewStudent();
		}
		Save();
		Print();
	}
	
	/**
	 * 打印所有学生信息
	 */
	public void Print(){
		System.out.println("学号\t\t姓名\t成绩");
		for(int i=1004;i>-1;i--)
		System.out.println(studentNumber[i]+"\t"+students.get(studentNumber[i]).getName()+"\t"+students.get(studentNumber[i]).getGrade());
	}
	
	/**
	 * 将students用ObjectOutputStream存入外存
	 */
	public void Save(){
		File file=new File("D:/students.txt");
		ObjectOutputStream os = null;
		if(!file.exists()||!file.isFile())
			try {
				file.createNewFile();
			} catch (IOException e1) {
				// TODO Auto-generated catch block
				e1.printStackTrace();
			}
		try{
			os=new ObjectOutputStream(new FileOutputStream(file));
			os.writeObject(students);
		}catch(Exception e){
			e.printStackTrace();
		}finally {
			try {
				os.close();
			} catch (IOException e) {
				// TODO Auto-generated catch block
				e.printStackTrace();
			}
		}
	}
	
	/**
	 * 读取外存中的数据,并将值赋给students和studentNumber
	 */
	public void Load(){
		File file=new File("D:/students.txt");
		ObjectInputStream is = null;
		
		if(!file.exists()||!file.isFile())
			return;
		try{
			is=new ObjectInputStream(new FileInputStream(file));
			Object obj= is.readObject();
			students=(HashMap<Integer, Student>) obj;
			Set<Integer> set = students.keySet();
			Iterator<Integer> it=set.iterator();
			int i=0;
			while(it.hasNext()){
				studentNumber[i++]=it.next();
			}
		}catch(Exception e){
			e.printStackTrace();
		}finally {
			try {
				is.close();
			} catch (IOException e) {
				// TODO Auto-generated catch block
				e.printStackTrace();
			}
		}
	}
	
	/**
	 * @param args
	 */
	public static void main(String args[]){
		StudentList list=new StudentList();
		list.run();

		System.out.print("------------------\n\n\n\n\n------------------\n");
		StudentList list2=new StudentList();
		list.Load();
		list.Print();
	}
}
