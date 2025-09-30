package com.demo.DemoTestNG;

import org.testng.annotations.AfterMethod;
import org.testng.annotations.AfterTest;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.BeforeTest;
import org.testng.annotations.Test;

public class DemoTest2 {
	
	@BeforeTest
	public void test1() {
		System.out.println("Before Every Test.....");
	}
	@AfterTest
	public void test2() {
		System.out.println("After Every Test......");
	}
	@Test(priority=1, description="This is B Login Test")
	public void blogin() {
		System.out.println("B Login Succesfull ......");
	}
	
	@Test(priority=2, description="This is A Login Test")
	public void alogin() {
		System.out.println("A Login Succesfull ......");
	}
	@BeforeMethod
	public void DBConnected() {
		System.out.println("Database Connected.....");
	}
	@AfterMethod
	public void DBDisconnected() {
		System.out.println("Database Disconnected.....");
	}
		
	
	
  @Test
  public void f() {
  }
}
