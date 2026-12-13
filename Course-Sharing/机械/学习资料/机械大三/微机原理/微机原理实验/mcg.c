/*
 * File:    mcg.c
 * Purpose: Driver for enabling the PLL in 1 of 4 options
 *
 * Notes:
 * Assumes the MCG mode is in the default FEI mode out of reset
 * One of 4 clocking oprions can be selected.
 * One of 16 crystal values can be used
 */
#include <MK60D10.h>
#include "mcg.h"

void pll_init(void)
{
	// First move to FBE mode
	MCG->C2 = 0;
	
	// after initialization of oscillator release latched state of oscillator and GPIO
	SIM->SCGC4 |= 0x10000000u;//SIM_SCGC4_LLWU_MASK;
	PMC->REGSC |= 0x8u;	//PMC_REGSC_ACKISO_MASK;
	
	
	// Select external oscilator and Reference Divider and clear IREFS to start ext osc
	// CLKS=2, FRDIV=3, IREFS=0, IRCLKEN=0, IREFSTEN=0
	MCG->C1 = 2<<6 | 7<<3;	//MCG_C1_CLKS(2) | MCG_C1_FRDIV(7);
	
	while (MCG->S & MCG_S_IREFST_MASK){}; // wait for Reference clock Status bit to clear
	
	while (((MCG->S & MCG_S_CLKST_MASK) >> MCG_S_CLKST_SHIFT) != 0x2){}; // Wait for clock status bits to show clock source is ext ref clk
	
	// Now in FBE
	MCG->C5 = MCG_C5_PRDIV0(0x18);
	
	// Ensure MCG_C6 is at the reset default of 0. LOLIE disabled, PLL disabled, clk monitor disabled, PLL VCO divider is clear
	MCG->C6 = 0x0;
	// Select the PLL VCO divider and system clock dividers depending on clocking option

	// Set system options dividers
	//MCG=PLL, core = MCG, bus = MCG/2, FlexBus = MCG/2, Flash clock= MCG/4
	SIM->CLKDIV1 = SIM_CLKDIV1_OUTDIV1(0) | SIM_CLKDIV1_OUTDIV2(1) 
				  | SIM_CLKDIV1_OUTDIV3(1) | SIM_CLKDIV1_OUTDIV4(3);

	// Set the VCO divider and enable the PLL for 96MHz, LOLIE=0, PLLS=1, CME=0, VDIV=24
	MCG->C6 = MCG_C6_PLLS_MASK | MCG_C6_VDIV0(24); //VDIV = 24 (x48)
					
	while (!(MCG->S & MCG_S_PLLST_MASK)){}; // wait for PLL status bit to set
	
	while (!(MCG->S & MCG_S_LOCK0_MASK)){}; // Wait for LOCK bit to set
	
	// Now running PBE Mode
	
	// Transition into PEE by setting CLKS to 0
	// CLKS=0, FRDIV=3, IREFS=0, IRCLKEN=0, IREFSTEN=0
	MCG->C1 &= ~MCG_C1_CLKS_MASK;
	
	// Wait for clock status bits to update
	while (((MCG->S & MCG_S_CLKST_MASK) >> MCG_S_CLKST_SHIFT) != 0x3){};
	
	// Now running PEE Mode
} //pll_init



