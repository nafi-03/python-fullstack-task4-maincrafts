# python-fullstack-task4-maincrafts

Role-Based Access Logic:

The application implements **Role-Based Access Control (RBAC)** to restrict access based on user roles.

 Roles Defined:

* **Admin**
* **User**

 Access Control Logic:

* After successful login, the user’s role is stored in the **session**
* Each protected route checks the user role before granting access

 Authorization Rules:

* **Admin Routes**

  * Accessible only if `session['role'] == 'admin'`
  * Includes dashboard, user management, and full API access

* **User Routes**

  * Accessible if `session['role'] == 'user'`
  * Limited access to general features

* Unauthorized users are redirected or denied access


 API Endpoints

The application provides RESTful APIs using Flask.

 Base URL:


/api


### Endpoints:

| Method | Endpoint       | Description          | Access     |
| ------ | -------------- | -------------------- | ---------- |
| GET    | /api/data      | Retrieve all data    | Admin/User |
| POST   | /api/data      | Create new data      | Admin      |
| PUT    | /api/data/<id> | Update existing data | Admin      |
| DELETE | /api/data/<id> | Delete data          | Admin      |

Request & Response Format:

* All APIs use **JSON format**
* Example request:


{
  "name": "Sample Data"
}

* Example response:


{
  "message": "Data created successfully"
}


 Security Flow:

The application follows basic security practices to ensure safe operations.

 1. Authentication Flow

* User logs in with credentials
* Password is verified using **hashed comparison**
* On success, session is created:


session['user_id']
session['role']

 2. Authorization Flow

* Every protected route checks:

if 'user_id' not in session:
    redirect to login


* Role verification:

if session['role'] != 'admin':
    deny access

3. Password Security

* Passwords are stored using **hashing (Werkzeug)**
* Plain text passwords are never stored

4. API Security

* APIs validate incoming JSON data
* Only authorized roles can access certain endpoints
* Invalid or unauthorized requests return proper error responses

5. Input Validation

* All user inputs are validated before processing
* Prevents invalid or harmful data submission

6. Session Management

* Secure session handling is used
* Users must be logged in to access protected routes

Conclusion:

This system ensures:

* Secure authentication
* Proper role-based authorization
* Controlled API access
* Protection against unauthorized usage
