def login_required(func):
    def wrapper(self, *args, **kwargs):
        if not hasattr(self, 'current_user') or self.current_user is None:
            print("You must be logged in .")
            return None
        return func(self, *args, **kwargs)
    return wrapper

def employer_required(func):
    def wrapper(self, *args, **kwargs):
        if self.current_user is None:
            print("You must be logged in to perform this action.")
            return None
        if self.current_user.role != "employer":
            print("You must be an employer .")
            return None
        return func(self, *args, **kwargs)
    return wrapper

def manager_required(func):
    def wrapper(self,*args, **kwargs):
        if self.current_user is None:
            print("You must be logged in to perform this action.")
            return None
        if self.current_user.role != "manager":
            print("You must be a manager to perform this action.")
            return None
        return func(self, *args, **kwargs)
    return wrapper 