class PassGen:
    def GenPass(self, lenght:int = 20):
        """"
            Generates a password without special(punctuation) characters 
        """
        import secrets
        import string
        __chars = string.ascii_letters + string.digits
        __password = str()
        while len(__password) < lenght:
            __password = __password + secrets.choice(__chars)
        return __password, print(__password)
    
    def HardGenPass(self,lenght:int = 20,limiter = tuple()):
        """"
            Generates a password with special(punctuation) characters 
            Example of limiter -> limiter=('!,#,$,%,&,\',(,),*,+,,,-,.,/,:,;,",<,=,>,?,@,[,\,],^,_,`,{,|,},~')
        """
        import secrets
        import string
        __chars = string.ascii_letters + string.digits + string.punctuation
        __password = str()
        while len(__password) < lenght:
            roll = secrets.choice(__chars)
            if roll in limiter:
                continue
            __password = __password + roll
            
        return __password, print(__password)

PassGen().GenPass()
PassGen().HardGenPass()