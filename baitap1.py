from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    """
    Abstract Base Class.
    Không thể khởi tạo trực tiếp.
    """

    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self):
        """
        Chỉ đọc.
        Không cho phép sửa trực tiếp từ bên ngoài.
        """
        return self.__working_hours

    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.__working_hours += hours

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, name):
        self._full_name = " ".join(name.upper().split())

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented

        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented

        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return (
            emp_code.startswith("RKE")
            and len(emp_code) == 10
        )

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate > 0:
            cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):

    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.kpi = progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )


class AdmissionStaff(BaseEmployee):

    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.revenue_generated += progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )


class HybridManager(Lecturer, AdmissionStaff):

    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.revenue_generated += progress

    def calculate_salary(self):

        base_salary = (
            self.working_hours *
            self.base_salary_rate
        )

        teaching_bonus = (
            self.teaching_slots * 500000
        )

        commission = (
            self.revenue_generated * 0.05
        )

        return (
            base_salary
            + teaching_bonus
            + commission
        )


class VietcombankCorporateService:

    def transfer_salary(self, employee, amount):
        print(
            "[VCB] Đã chuyển",
            f"{amount:,.0f} VND tới",
            employee.emp_code
        )


class TechcombankCorporateService:

    def transfer_salary(self, employee, amount):
        print(
            "[TCB] Đã chuyển",
            f"{amount:,.0f} VND tới",
            employee.emp_code
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(
            employee,
            amount
        )
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp "
            "không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật"
        )


def show_employee(employee):

    print("\n--- THÔNG TIN NHÂN SỰ ---")

    print("Loại:", type(employee).__name__)
    print("Tổ chức:", employee.company_name)
    print("Mã:", employee.emp_code)
    print("Tên:", employee.full_name)
    print("Giờ làm:", employee.working_hours)

    if isinstance(employee, Lecturer):
        print("Ca dạy:", employee.teaching_slots)

    if isinstance(employee, AdmissionStaff):
        print(
            "Doanh số:",
            f"{employee.revenue_generated:,.0f}"
        )

    print("\nMRO:")

    for cls in type(employee).mro():
        print(cls.__name__)


employees = []
current_employee = None

while True:

    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới")
    print("2. Xem thông tin & MRO")
    print("3. Ghi nhận công nhật & KPI")
    print("4. Tính lương")
    print("5. Overloading")
    print("6. Giải ngân lương")
    print("7. Thoát")

    choice = input("Chọn: ")

    if choice == "1":

        print("1. Lecturer")
        print("2. Admission")
        print("3. Hybrid")

        t = input("Loại: ")

        code = input("Mã: ")

        if not BaseEmployee.validate_employee_code(code):
            print(
                "Mã nhân sự không hợp lệ! "
                "Phải gồm đúng 10 ký tự và bắt đầu bằng RKE."
            )
            continue

        name = input("Tên: ")

        if t == "1":
            current_employee = Lecturer(code, name)

        elif t == "2":
            current_employee = AdmissionStaff(code, name)

        elif t == "3":
            current_employee = HybridManager(code, name)

        else:
            print("Loại không hợp lệ.")
            continue

        employees.append(current_employee)

        print("Tuyển dụng thành công!")
        print(current_employee.full_name)

    elif choice == "2":

        if current_employee is None:
            print("Chưa có nhân sự.")
        else:
            show_employee(current_employee)

    elif choice == "3":

        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        print("1. Conduct class")
        print("2. Update KPI")

        action = input("Chọn: ")

        try:

            if action == "1":

                if isinstance(
                    current_employee,
                    (Lecturer, HybridManager)
                ):
                    current_employee.conduct_class()
                    print("Đã ghi nhận ca dạy.")

                else:
                    print("Không hỗ trợ.")

            elif action == "2":

                value = float(input("Nhập giá trị: "))

                current_employee.update_kpi(value)

                print("Cập nhật thành công.")

        except ValueError as e:
            print(e)

    elif choice == "4":

        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        salary = current_employee.calculate_salary()

        print(
            f"Tổng lương: {salary:,.0f} VND"
        )

    elif choice == "5":

        if len(employees) < 2:
            print("Cần ít nhất 2 nhân sự.")
            continue

        other = employees[0]

        if other == current_employee:
            other = employees[1]

        print(
            "__lt__:",
            current_employee < other
        )

        print(
            "__add__:",
            current_employee + other
        )

    elif choice == "6":

        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        amount = float(
            input("Số tiền: ")
        )

        print("1. Vietcombank")
        print("2. Techcombank")

        bank = input("Chọn: ")

        if bank == "1":
            service = VietcombankCorporateService()
        else:
            service = TechcombankCorporateService()

        execute_payroll(
            service,
            current_employee,
            amount
        )

    elif choice == "7":
        print("Cảm ơn đã sử dụng hệ thống.")
        break

    else:
        print("Lựa chọn không hợp lệ.")