import sys
from NetworkSecurity.logging import logger
class NetworkSecurityException(Exception):
    def __init__(self,error_msg,error_details:sys):
        self.error_msg = error_msg
        _,_,exc_tab = error_details.exc_info()

        self.lineno = exc_tab.tb_lineno
        self.file_name = exc_tab.tb_frame.f_code.co_filename

    def __str__(self):
        return "Error occurred in python script name [{0}] line no. [{1}] error message [{2}]".format(self.file_name,self.lineno,str(self.error_msg))
    
    # if __name__ =='__main__':
    #     try:
    #         logger.logging.info("Enter try block")
    #         a = 1/0
    #         print("This will not be printed",a)
    #     except Exception as e:
    #         raise NetworkSecurityException(e,sys)