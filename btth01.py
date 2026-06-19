from abc import ABC, abstractmethod

class BaseEmployee(ABC):

    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self,emp_code,full_name,working_hours=0):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = working_hours
    @property
    def working_hours(self):
        return self.__working_hours

    def _set_working_hours(self, hours):
        self.__working_hours = hours

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, name):
        self.__full_name = " ".join(
            name.split()
        ).upper()

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other,BaseEmployee):
            return NotImplemented
        return (self.working_hours + other.working_hours)

    def __lt__(self, other):
        if not isinstance(other,BaseEmployee):
            return NotImplemented
        return (self.working_hours < other.working_hours)

    @staticmethod
    def validate_employee_code(code):
        return (code.startswith("RKE") and len(code) == 10)

    @classmethod
    def update_base_salary_rate(cls,new_rate):
        cls.base_salary_rate = new_rate

    def show_info(self):
        print(f"Mã nhân sự: {self.emp_code}")
        print(f"Họ tên: {self.full_name}")
        print(f"Giờ làm việc: {self.working_hours}")

class Lecturer(BaseEmployee):
    def __init__(self,emp_code,full_name,teaching_slots=0,working_hours=0):
        super().__init__(emp_code,full_name,working_hours)
        self.teaching_slots = teaching_slots
        self.kpi = 0

    def calculate_salary(self):
        return (self.working_hours* self.base_salary_rate + self.teaching_slots * 500000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.kpi = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self._set_working_hours(self.working_hours + 2)

class AdmissionStaff(BaseEmployee):
    def __init__(self,emp_code,full_name,kpi_target,revenue_generated=0,working_hours=0):
        super().__init__(emp_code,full_name,working_hours)
        self.kpi_target = kpi_target
        self.revenue_generated = revenue_generated

    def calculate_salary(self):
        return (self.working_hours* self.base_salary_rate + self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress

class HybridManager(Lecturer,AdmissionStaff):
    def __init__(self,emp_code,full_name,teaching_slots,kpi_target,revenue_generated=0,working_hours=0):
        BaseEmployee.__init__(self,emp_code,full_name,working_hours)

        self.teaching_slots = teaching_slots
        self.kpi_target = kpi_target
        self.revenue_generated = revenue_generated

    def calculate_salary(self):
        return (self.working_hours* self.base_salary_rate + self.teaching_slots * 500000 + self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress

class VietcombankCorporateService:
    def transfer_salary(self,employee,amount):
        print(f"[VCB] Đã chuyển {amount:,.0f} VND cho {employee.emp_code}")

class TechcombankCorporateService:
    def transfer_salary(self,employee,amount):
        print(f"[TCB] Đã chuyển {amount:,.0f} VND cho {employee.emp_code}")

def execute_payroll(payment_service,employee,amount):
    try:
        payment_service.transfer_salary(employee,amount)
        print("Giải ngân thành công!")
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")

def main():
    emp1 = HybridManager("RKE0012345","le hoang nam",20,100000000,50000000,160)
    emp2 = Lecturer("RKE0099999","nguyen van an",15,180)

    print("---------- THÔNG TIN ----------")
    emp1.show_info()

    print("---------- TÍNH LƯƠNG ----------")
    print(f"{emp1.calculate_salary():,.0f} VND")

    print("---------- OVERLOADING ----------")
    print(emp1 < emp2)
    print(emp1 + emp2)

    print("---------- MRO ----------")
    for cls in HybridManager.mro():
        print(cls.__name__)

    print("---------- DUCK TYPING ----------")
    bank = VietcombankCorporateService()
    execute_payroll(bank,emp1,emp1.calculate_salary())

if __name__ == "__main__":
    main()