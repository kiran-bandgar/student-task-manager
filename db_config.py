import mysql.connector

def get_database_connection():

    connection = mysql.connector.connect(

        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="2hV55A2EpRPrFSB.root",
        password="1yvQdOFI8VK8hBHA",
        database="student_task_manager",
        port="4000"
    )

    return connection