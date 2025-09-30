
package com.demo.DemoTestNG;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertTrue;

import org.testng.annotations.Test;
import org.testng.asserts.SoftAssert;

public class testSoftAssert {
	@Test
	public void soft() {
		SoftAssert softAssert = new SoftAssert();
		
		System.out.println("Test Started......");
		
		softAssert.assertEquals("Hello", "Hi"); //Fail but test continues
		System.out.println("First assertion passed");
		
		softAssert.assertTrue(5 < 2); // Fail but test continues
		System.out.println("Second assertion passed");
		
		softAssert.assertEquals(10, 10); //Pass
		System.out.println("Third assertion passed");
		
		//Important: Collect all failures
		softAssert.assertAll();
	}
	
  @Test
  public void f() {
  }
}
