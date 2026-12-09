# Django Authentication System
# Django Authentication System is a built-in system used to manage users and control 
# who can access our application.

# Great — you're asking how to build a login/logout system in Django using:

# ✅ Django's inbuilt User model
# ✅ No custom forms.py
# ✅ Using functions: authenticate(), login(), logout()
# ✅ Protecting views with @login_required


# Django built-in authentication functions
# Function	            Purpose
# authenticate()	    Verifies username and password, returns User object or None
# login(request, user)	Logs the user in and starts the session
# logout(request)	    Ends the session and logs out the user
# get_user_model()	    Gets the active User model
# check_password()	    Checks whether a password matches

# authentication decorators
# @login_required	    Restricts view access to authenticated users only
# @permission_required	Requires a particular permission
# @user_passes_test	    Checks a custom user condition



