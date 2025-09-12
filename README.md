# <span style="font-size:2em;font-weight:bold;">Authentication API with Django Rest Framework and Simple JWT</span>

<span style="font-size:1.15em;">This project is an <strong>Authentication and User Management API</strong> built with <strong>Django Rest Framework</strong> and <strong>Simple JWT</strong>.<br>
It includes features such as user registration, login, logout, profile management, password change, password reset through email, and admin-only endpoints.</span>

## <span style="font-weight:bold;">Features</span>

- <strong>Custom User registration</strong>
- <strong>User login & logout with JWT authentication</strong>
- <strong>View & update user profile</strong>
- <strong>Password change for authenticated users</strong>
- <strong>Password reset through email (with token validation)</strong>
- <strong>Duplicate email validation & expired token handling</strong>
- <strong>Admin endpoints for user management</strong>

## <span style="font-weight:bold;">API Reference</span>

<table>
	<thead>
		<tr>
			<th style="text-align:left;">URL</th>
			<th style="text-align:left;">Method</th>
			<th style="text-align:left;">Description</th>
		</tr>
	</thead>
	<tbody>
		<tr><td><code>api/user/register/</code></td><td><strong>POST</strong></td><td>Register a new user</td></tr>
		<tr><td><code>api/user/login/</code></td><td><strong>POST</strong></td><td>User login with credentials and JWT token</td></tr>
		<tr><td><code>api/user/logout/</code></td><td><strong>POST</strong></td><td>Logout and blacklist refresh token</td></tr>
		<tr><td><code>api/user/profile/</code></td><td><strong>GET</strong></td><td>Get logged-in user profile</td></tr>
		<tr><td><code>api/user/profile/update/</code></td><td><strong>PUT</strong></td><td>Update logged-in user profile</td></tr>
		<tr><td><code>api/user/changepassword/</code></td><td><strong>POST</strong></td><td>Change user password (authenticated)</td></tr>
		<tr><td><code>api/user/send-reset-password-email/</code></td><td><strong>POST</strong></td><td>Send reset password email</td></tr>
		<tr><td><code>api/user/reset-password/&lt;uidb64&gt;/&lt;token&gt;/</code></td><td><strong>POST</strong></td><td>Reset password using token</td></tr>
		<tr><td><code>api/admin/users/</code></td><td><strong>GET</strong></td><td>List all users (admin only)</td></tr>
		<tr><td><code>api/admin/users/&lt;id&gt;/</code></td><td><strong>GET</strong></td><td>Retrieve specific user by ID (admin only)</td></tr>
	</tbody>
</table>

## <span style="font-weight:bold;">Contributing</span>

<span style="font-size:1.05em;">Contributions are welcome. Please <strong>fork</strong> the repository and create a new branch for your feature or bug fix. Once you have made your changes, submit a <strong>pull request</strong> and your changes will be reviewed.</span>
