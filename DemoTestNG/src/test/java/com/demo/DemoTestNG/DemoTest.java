package com.demo.DemoTestNG;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertTrue;

import org.testng.annotations.Test;

public class DemoTest {
	
	@Test
	public void DemoAssert() {
		System.out.println("Test Started...");
		
		//Hard Assertion
		assertEquals("Hello", "Hello"); //Pass
		System.out.println("First assertion passed");
		
		assertTrue(5 > 2); // Pass
		System.out.println("Second assertion passed");
		
		assertEquals(10, 20); //Fail -> Execution stops here
		System.out.println("This line will NOT execute");
		
		assertTrue(7 > 2); // Pass
		System.out.println("Second assertion passed");
	}
	
  @Test
  public void f() {
  }
}
