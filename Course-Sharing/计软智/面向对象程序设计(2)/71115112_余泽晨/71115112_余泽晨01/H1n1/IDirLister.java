package H1n1;

import java.io.File;

/**
 * @author 83849
 *
 */
public interface IDirLister {
	/**
	 * list files matching the filter by last modfied time and print
	 * 
	 * @param file 要搜索的文件
	 * @param filter 文件过滤器
	 * @param comparator 比较器
	 * @param order  文件排序顺序,1表示升序,2表示降序
	 */
	public void listDir(File file,DirFilter filter,DirComparator comparator,int order);
}
