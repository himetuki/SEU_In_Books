/*
 * irq.c
 *
 *  Created on: Sep 21, 2014
 *      Author: zhouyj
 */

#include <MK60D10.h>

/***********************************************************************/
/*
 * Initialize the NVIC to enable the specified IRQ.
 * 
 * NOTE: The function only initializes the NVIC to enable a single IRQ. 
 * Interrupts will also need to be enabled in the ARM core. This can be 
 * done using the EnableInterrupts macro.
 *
 * Parameters:
 * irq    irq number to be enabled (the irq number NOT the vector number)
 */

void enable_irq (int irq)
{
    int div;
    
    /* Determine which of the NVICISERs corresponds to the irq */
    div = irq/32;
    
    switch (div)
    {
    	case 0x0:
              NVIC->ICPR[0] |= 1 << (irq%32);
              NVIC->ISER[0] |= 1 << (irq%32);
              break;
    	case 0x1:
              NVIC->ICPR[1] |= 1 << (irq%32);
              NVIC->ISER[1] |= 1 << (irq%32);
              break;
    	case 0x2:
              NVIC->ICPR[2] |= 1 << (irq%32);
              NVIC->ISER[2] |= 1 << (irq%32);
              break;
    }              
}
/***********************************************************************/
/*
 * Initialize the NVIC to disable the specified IRQ.
 * 
 * NOTE: The function only initializes the NVIC to disable a single IRQ. 
 * If you want to disable all interrupts, then use the DisableInterrupts
 * macro instead. 
 *
 * Parameters:
 * irq    irq number to be disabled (the irq number NOT the vector number)
 */

void disable_irq (int irq)
{
    int div;
    
    /* Determine which of the NVICICERs corresponds to the irq */
    div = irq/32;
    
    switch (div)
    {
    	case 0x0:
               NVIC->ICER[0] |= 1 << (irq%32);
              break;
    	case 0x1:
              NVIC->ICER[1] |= 1 << (irq%32);
              break;
    	case 0x2:
              NVIC->ICER[2] |= 1 << (irq%32);
              break;
    }              
}
