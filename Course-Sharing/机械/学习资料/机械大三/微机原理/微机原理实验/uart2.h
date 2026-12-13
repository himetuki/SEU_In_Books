/*
 * uart2.h
 *
 *  Created on: Oct 14, 2014
 *      Author: zhouyj
 */

#ifndef UART2_H_
#define UART2_H_

void uart2_init(int baud);
char uart2_getchar (void);
void uart2_putchar(char ch);
void uart2_putstring(char *str); 

extern unsigned char UART2_RecBuf[256],UART2_RecHandle,UART2_RecLength,UART2_AnaHandle;

#endif 
