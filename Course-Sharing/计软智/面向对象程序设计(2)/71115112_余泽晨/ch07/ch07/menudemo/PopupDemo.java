package cn.edu.seu.cose.javacourse.ch07.menudemo;

import java.awt.event.*;
import javax.swing.*;

/**一个简单的Popup菜单例子
 * @author Spark
 *
 */
public class PopupDemo {

	public PopupDemo() {
		JFrame frame = new JFrame("PopupDemo");
		frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
		JPanel jp = new JPanel();
		JButton button = new JButton("Button");
		button.addMouseListener(new PopupListener());
		jp.add(button);
		frame.add(jp);
		frame.setSize(100, 100);
		frame.setVisible(true);
	}

	/**用于监听鼠标右击事件的监听器
	 * @author Spark
	 *
	 */
	private class PopupListener implements MouseListener {

		/* 只考虑鼠标右击的情况
		 * @see java.awt.event.MouseListener#mouseClicked(java.awt.event.MouseEvent)
		 */
		@Override
		public void mouseClicked(MouseEvent e){
			//MouseEvent.BUTTON3表示鼠标右键点击
			if (e.getButton() == MouseEvent.BUTTON3){
				JPopupMenu popupMenu = new JPopupMenu();
				JMenuItem menuItem1 = new JMenuItem("Operation one");
				JMenuItem menuItem2 = new JMenuItem("Operation two");
				popupMenu.add(menuItem1);
				popupMenu.add(menuItem2);
				//将Popup菜单显示在屏幕当前位置（与JButton处于同一位置）
				popupMenu.show(e.getComponent(), e.getX(), e.getY());
			}
		}

		@Override
		public void mouseEntered(MouseEvent e) {
			// Nothing to do
		}

		@Override
		public void mouseExited(MouseEvent e) {
			// Nothing to do
		}

		@Override
		public void mousePressed(MouseEvent e) {
			// Nothing to do
		}

		@Override
		public void mouseReleased(MouseEvent e) {
			// Nothing to do
		}

	}

	public static void main(String[] args) {
		PopupDemo demo = new PopupDemo();
	}
}
