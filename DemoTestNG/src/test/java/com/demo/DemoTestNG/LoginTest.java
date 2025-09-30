package com.demo.DemoTestNG;

import org.testng.annotations.Parameters;
import org.testng.annotations.Test;

public class LoginTest {
	
	@Test
	@Parameters({"username", "password"})
	public void loginTest(String user, String pass) {
		System.out.println("Logging in with username : " + user + " and Password : " + pass);
		// Simulate login validation
		if (user.equals("admin") && pass.equals("admin123")) {
			System.out.println("Login Successful!");
		} else {
			System.out.println("Login Failed!");
			}
	}
}