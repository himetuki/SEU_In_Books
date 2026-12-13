#include "MK60D10.h"
#include "irq.h"
#include <string.h>

#define periph_clk  48000000

unsigned char UART2_RecBuf[256],UART2_RecHandle=0,UART2_AnaHandle=0,UART2_RecLength=0;

void uart2_init(int baud){
register unsigned int sbr, brfa;
unsigned char temp;
      // UART is alt3 function for this pin
      PORTD->PCR[2] |= 0x03<<8;		 
      PORTD->PCR[3] |= 0x03<<8;	 
      SIM->SCGC4 |= 1<<12;
      // Make sure that the transmitter and receiver are disabled
      UART2->C2 &= ~(1<<3 | 1<<2);
      //Configure the UART for 8-bit mode, no parity 
      UART2->C1 = 0;
      sbr = (unsigned int)(periph_clk /(baud * 16));
      // Save the current value of the UARTx_BDH except for the SBR field
     temp = UART2->BDH & ~(0x1F);  
     UART2->BDH = temp | ((sbr & 0x1F00) >> 8);
     UART2->BDL = (unsigned char)(sbr);
     // Determine if a fractional divider is needed
     brfa = (((periph_clk *32)/(baud * 16)) - (sbr * 32))  & 0x1F;    
     // Save the UARTx_C4 register except for the BRFA field
     temp = UART2->C4 & ~(0x1F);
     
     UART2->C4= temp |  brfa;    

     //Enable receiver and transmitter 
     UART2->C2 |= (1<<3 | 1<<2 | 1<<5);
		 /* Enable UART2 interrupts in NVIC */
     enable_irq(49); //UART2 status Vector is 65. IRQ# is 65-16=49

 }

void uart2_putchar ( char ch){
   /* Wait until space is available in the FIFO */
    while(!(UART2->S1 & UART_S1_TDRE_MASK));
    
    /* Send the character */
    UART2->D = (unsigned char)ch;
 }


char uart2_getchar (void)
{
    /* Wait until character has been received */
    while (!(UART2->S1 & UART_S1_RDRF_MASK));
    
    /* Return the 8-bit data from the receiver */
    return UART2->D;
}

void uart2_putstring(char *str){
		unsigned int i,len;
		len = strlen(str);
		for(i=0;i<len;i++)
		uart2_putchar(str[i]);
}

void UART2_RX_TX_IRQHandler(void)
{
	if(UART2->S1 & UART_S1_RDRF_MASK)
	{
		UART2_RecBuf[UART2_RecHandle] = UART2->D;

		UART2_RecHandle++;
		UART2_RecLength++;
  }
}
