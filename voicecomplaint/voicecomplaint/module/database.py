
import pymysql


class Database:
    def connect(self):
        # return pymysql.connect("phonebook-mysql", "dev", "dev", "crud_flask")

        return pymysql.connect(host="localhost", user="root", password="root1234", database="complaints", charset='utf8mb4')

    def read(self, id):
        con = Database.connect(self)
        cursor = con.cursor()

        #try:
        if id == None:
            cursor.execute("SELECT * FROM complaints order by name asc")
        else:
            cursor.execute("SELECT * FROM complaints where id = %s order by name asc", (id,))

        return cursor.fetchall()
        #except:
         #   return ()
        #finally:
        con.close()

    def insert(self, data):
        con = Database.connect(self)
        cursor = con.cursor()

        try:
            cursor.execute("INSERT INTO complaints(name, phone, email, address, department, cdes) VALUES(%s, %s, %s,%s, %s, %s)",
                           (data['name'], data['phone'], data['email'],data['address'], data['department'], data['cdes'],))
            con.commit()

            return True
        except:
            con.rollback()

            return False
        finally:
            con.close()

    def update(self, id, data):
        con = Database.connect(self)
        cursor = con.cursor()

        try:
            cursor.execute("UPDATE complaints set name = %s, phone = %s, address = %s,email = %s, department = %s, cdes = %s,cstatus=%s where id = %s",
                           (data['name'], data['phone'], data['address'],data['email'], data['department'], data['cdes'],data['cstatus'], id,))
            con.commit()

            return True
        except:
            con.rollback()

            return False
        finally:
            con.close()

    def delete(self, id):
        con = Database.connect(self)
        cursor = con.cursor()

        try:
            cursor.execute("DELETE FROM complaints where id = %s", (id,))
            con.commit()

            return True
        except:
            con.rollback()

            return False
        finally:
            con.close()
