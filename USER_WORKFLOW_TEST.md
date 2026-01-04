# Complete User Workflow Test

## Test: Complete User Workflow - register → login → create task → view tasks → update task → delete task

### Prerequisites
- Backend service running on http://localhost:8000
- Frontend service running on http://localhost:3000
- Database connection available

### Test Steps

1. **Register a new user**
   - Navigate to http://localhost:3000/register
   - Fill in registration form with valid email, password, and name
   - Submit the form
   - Verify successful registration and redirect to login or dashboard

2. **Login with the new user**
   - Navigate to http://localhost:3000/login (if not already redirected)
   - Fill in login form with registered email and password
   - Submit the form
   - Verify successful login and redirect to dashboard/my tasks

3. **Create a new task**
   - Navigate to the tasks page (http://localhost:3000/tasks)
   - Click "Add Task" button
   - Fill in task form with title and optional description
   - Submit the form
   - Verify task appears in the task list

4. **View tasks**
   - Verify the created task is visible in the task list
   - Verify task details (title, description, creation date) are correct
   - Test filtering and sorting functionality if available

5. **Update the task**
   - Click "Edit" button on the created task
   - Modify the task title or description
   - Save the changes
   - Verify the task is updated in the task list

6. **Toggle task completion**
   - Click the checkbox to toggle the task's completion status
   - Verify the task's completion status is updated in the UI

7. **Delete the task**
   - Click "Delete" button on the task
   - Confirm deletion if prompted
   - Verify the task is removed from the task list

### Expected Results
- All steps complete without errors
- User authentication is maintained throughout the workflow
- All tasks are properly associated with the authenticated user
- No tasks from other users are visible
- All operations return appropriate success responses
- UI updates correctly after each operation

### Success Criteria
- Registration and login complete successfully
- Task creation, viewing, updating, and deletion all work as expected
- User isolation is maintained (user only sees their own tasks)
- All operations complete within reasonable time (under 3 seconds each)
- No console errors during the workflow
- All API calls return appropriate status codes (200, 201, 204 for success)

### Notes
- This test should be performed with a new user account to ensure clean state
- Verify that the user cannot see tasks from other users
- Check that the user cannot modify or delete tasks that don't belong to them
- Verify that all operations require valid authentication