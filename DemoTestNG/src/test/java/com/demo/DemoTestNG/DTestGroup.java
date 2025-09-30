package com.demo.DemoTestNG;

import org.testng.annotations.Test;

public class DTestGroup {
  @Test(priority=1, groups="first")
  public void blogin() {
	  System.out.println("b login Succesful...");
  }

  @Test(priority=1, groups="two")
  public void alogin() {
	  System.out.println("a login Succesful...");
  }

  @Test(priority=1, groups="first")
  public void clogin() {
	  System.out.println("c login Succesful...");
  }
  
  @Test(priority=1, groups="two")
  public void dlogin() {
	  System.out.println("d login Succesful...");
  }

  @Test(priority=1, groups="first")
  public void elogin() {
	  System.out.println("e login Succesful...");
  }
  
  @Test(priority=1, groups="two")
  public void flogin() {
	  System.out.println("f login Succesful...");
  }
  
  public void f() {
  }
}
