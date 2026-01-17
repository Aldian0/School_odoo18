from odoo import models, fields, api
from datetime import date



class COllegeDAshboard(models.Model):
    _name = 'college.dashboard'
    _description = 'College Dashboard'
    _rec_name = 'name'

    

    name = fields.Char(string='Dashboard Name', default='College Dashboard', readonly=True)

    total_students = fields.Integer(string='Total Students', store=True, search=True)
    total_faculty = fields.Integer(string='Total Faculties / Teachers', store=True)
    total_courses = fields.Integer(string='Total Courses', store=True)
    total_departments = fields.Integer(string='Total Departments', store=True)
    classes_running_today = fields.Integer(string='Classes Running Today', store=True)
    new_admissions_month = fields.Integer(string='New Admissions (This Month)', store=True)
    total_graduated = fields.Integer(string='Total Graduated Students', store=True)

    attendance_present = fields.Integer(string='Attendance Today (Present)', store=True)
    attendance_absent = fields.Integer(string='Attendance Today (Absent)', store=True)
    attendance_percent = fields.Float(string='Attendance Today (%)', digits=(5,2), store=True)

    def _safe_count(self, college_dashboard, domain=None):
        """Return count for model_name safely (0 if model not available)."""
        domain = domain or []
        try:
            return self.env[college_dashboard].search_count(domain)
        except Exception:
            return 0
        
    @api.depends()
    def _compute_overview(self):
        """Compute all overview numbers. This runs on read; safe if other models missing."""
        today = date.today()
        first_of_month = today.replace(day=1)
        admissions_domain = [('create_date', '>=', first_of_month.strftime('%Y-%m-%d 00:00:00'))]

        for rec in self:
            # Basic counts (try common model names used in many college modules)
            rec.total_students = rec._safe_count('college.student') or rec._safe_count('student.student') or rec._safe_count('res.partner', [('is_student','=',True)])
            rec.total_faculty = rec._safe_count('college.faculty') or rec._safe_count('res.partner', [('is_teacher','=',True)]) or rec._safe_count('hr.employee', [('is_teacher','=',True)])
            rec.total_courses = rec._safe_count('college.course') or rec._safe_count('course.course')
            rec.total_departments = rec._safe_count('college.department') or rec._safe_count('hr.department')

            # Classes running today
            rec.classes_running_today = rec._safe_count('college.class', [('date','=', today.strftime('%Y-%m-%d'))]) \
                or rec._safe_count('course.session', [('start_date','<=', today.strftime('%Y-%m-%d')), ('end_date','>=', today.strftime('%Y-%m-%d'))])

            # New admissions this month
            rec.new_admissions_month = rec._safe_count('college.admission', admissions_domain) or rec._safe_count('student.application', admissions_domain)

            # Graduated students
            graduated = rec._safe_count('college.student', [('state','=','graduated')])
            if graduated == 0:
                graduated = rec._safe_count('college.student', [('graduated','=',True)])
            rec.total_graduated = graduated

            # Attendance today (present / absent) - try common models
            att_present = rec._safe_count('college.attendance', [('date', '=', today.strftime('%Y-%m-%d')), ('present','=',True)])
            att_absent = rec._safe_count('college.attendance', [('date', '=', today.strftime('%Y-%m-%d')), ('present','=',False)])
            if att_present == 0 and att_absent == 0:
                att_present = rec._safe_count('attendance.record', [('date', '=', today.strftime('%Y-%m-%d')), ('present','=',True)])
                att_absent = rec._safe_count('attendance.record', [('date', '=', today.strftime('%Y-%m-%d')), ('present','=',False)])
            rec.attendance_present = att_present
            rec.attendance_absent = att_absent
            total_att = att_present + att_absent
            rec.attendance_percent = (att_present / total_att * 100.0) if total_att > 0 else 0.0

