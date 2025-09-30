package com.demo.DemoTestNG;

import org.testng.annotations.Test;

public class ParallelMethodsTest {
	public void testOne() {
		System.out.ptintln("Test One | Thread ID: "
				+ " " + Thread.currentThread().getID());
	}
	
	public void testTwo() {
		System.out.println("Test Two | Thread ID: "
				+ " " + Thread.currentThread().getID());
	}
	
	public void testThree() {
		System.out.println("Test Three | Thread ID: "
				+ " " + Thread.currentThread().getID());
	}
  @Test
  public void f() {
  }
}
