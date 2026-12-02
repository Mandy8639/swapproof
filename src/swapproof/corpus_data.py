"""SwapProof frozen synthetic corpus.

ALL DATA IN THIS MODULE IS SYNTHETIC AND FICTIONAL.
Company "Meridian Lane Logistics" and product "LaneDesk" do not exist.
No real people, customers, prices, policies, incidents, or contracts are described.
This module is pure data: no I/O, no imports, no side effects.
"""

# Roles universe: customer, support_rep, employee, manager, admin
_ALL = ["customer", "support_rep", "employee", "manager", "admin"]
_INTERNAL = ["support_rep", "employee", "manager", "admin"]
_EMP = ["employee", "manager", "admin"]
_MGR = ["manager", "admin"]
_ADMIN = ["admin"]

DOCS = [
    # ---------------- PUBLIC (5) ----------------
    {"id": "doc-public-pricing", "title": "LaneDesk Public Pricing", "category": "product", "tier": "public", "roles": _ALL, "version": 1, "facts": [
        {"fact_id": "pricing.starter_monthly", "key": "Starter plan monthly price", "value": "$49 per month", "span": "The Starter plan costs $49 per month per workspace.", "question": "How much does the Starter plan cost per month?"},
        {"fact_id": "pricing.growth_monthly", "key": "Growth plan monthly price", "value": "$149 per month", "span": "The Growth plan costs $149 per month per workspace.", "question": "What is the monthly price of the Growth plan?"},
        {"fact_id": "pricing.enterprise_monthly", "key": "Enterprise plan monthly price", "value": "$499 per month", "span": "The Enterprise plan costs $499 per month per workspace.", "question": "How much is the Enterprise plan per month?"},
        {"fact_id": "pricing.free_trial_days", "key": "Free trial length", "value": "14 days", "span": "New customers receive a free trial lasting 14 days.", "question": "How long is the free trial for new customers?"},
        {"fact_id": "pricing.annual_discount", "key": "Annual billing discount", "value": "20%", "span": "Customers who pay annually receive a discount of 20% compared to monthly billing.", "question": "What discount do customers get for paying annually?"},
    ]},
    {"id": "doc-public-faq", "title": "LaneDesk Public FAQ", "category": "support", "tier": "public", "roles": _ALL, "version": 1, "facts": [
        {"fact_id": "faq.support_hours", "key": "Support availability", "value": "24/7", "span": "Our support team is available 24/7 for all customers.", "question": "When is the support team available?"},
        {"fact_id": "faq.password_reset_expiry", "key": "Password reset link expiry", "value": "15 minutes", "span": "A password reset link expires after 15 minutes.", "question": "How long does a password reset link last?"},
        {"fact_id": "faq.max_users_starter", "key": "Starter plan max users", "value": "10 users", "span": "The Starter plan allows up to 10 users per workspace.", "question": "How many users can be on the Starter plan?"},
        {"fact_id": "faq.data_export_format", "key": "Data export formats", "value": "CSV and JSON", "span": "You can export your shipment data in CSV and JSON formats.", "question": "In what formats can I export shipment data?"},
        {"fact_id": "faq.refund_window", "key": "Refund window", "value": "30 days", "span": "Refunds are available within 30 days of purchase.", "question": "Within how long can I request a refund after purchase?"},
    ]},
    {"id": "doc-public-product-tiers", "title": "LaneDesk Product Tiers and Features", "category": "product", "tier": "public", "roles": _ALL, "version": 1, "facts": [
        {"fact_id": "product.tiers.starter_shipments", "key": "Starter tier shipment allowance", "value": "500 shipments per month", "span": "The Starter tier includes 500 shipments per month.", "question": "How many shipments per month does the Starter tier include?"},
        {"fact_id": "product.tiers.growth_shipments", "key": "Growth tier shipment allowance", "value": "5,000 shipments per month", "span": "The Growth tier includes 5,000 shipments per month.", "question": "How many shipments per month are included in the Growth tier?"},
        {"fact_id": "product.tiers.enterprise_sso", "key": "Enterprise SSO feature", "value": "single sign-on (SSO)", "span": "The Enterprise tier includes single sign-on (SSO) for all users.", "question": "What sign-on feature does the Enterprise tier include?"},
        {"fact_id": "product.tiers.growth_tracking", "key": "Growth tier tracking feature", "value": "real-time tracking", "span": "The Growth tier includes real-time tracking for every shipment.", "question": "What tracking does the Growth tier provide?"},
        {"fact_id": "product.tiers.enterprise_shipments", "key": "Enterprise shipment allowance", "value": "unlimited shipments", "span": "The Enterprise tier includes unlimited shipments with no monthly cap.", "question": "Is there a shipment cap on the Enterprise tier?"},
    ]},
    {"id": "doc-public-sla-overview", "title": "LaneDesk Service Availability Overview", "category": "product", "tier": "public", "roles": _ALL, "version": 1, "facts": [
        {"fact_id": "sla.public_response_critical", "key": "Public critical incident first response target", "value": "1 hour", "span": "For critical public incidents, our target first response time is 1 hour.", "question": "What is the target first response time for critical public incidents?"},
        {"fact_id": "sla.public_status_page", "key": "Public status page address", "value": "status.meridianlane.example", "span": "Service status is published at status.meridianlane.example for all customers.", "question": "Where is LaneDesk service status published?"},
        {"fact_id": "sla.public_maintenance_window", "key": "Scheduled maintenance window", "value": "Sundays 02:00-04:00 UTC", "span": "Scheduled maintenance occurs on Sundays 02:00-04:00 UTC.", "question": "When does scheduled maintenance occur?"},
        {"fact_id": "sla.public_uptime_credit", "key": "Public uptime shortfall credit", "value": "10% credit", "span": "If monthly uptime falls below the guaranteed level, customers receive a 10% credit.", "question": "What do customers receive if monthly uptime falls below the guaranteed level?"},
    ]},
    {"id": "doc-public-security-basics", "title": "Account Security Basics", "category": "policy", "tier": "public", "roles": _ALL, "version": 1, "facts": [
        {"fact_id": "security.password_min_length_public", "key": "Minimum password length", "value": "12 characters", "span": "Your LaneDesk password must be at least 12 characters long.", "question": "How long must a LaneDesk password be at minimum?"},
        {"fact_id": "security.mfa_method_public", "key": "Recommended MFA method", "value": "authenticator app", "span": "We recommend enabling multi-factor authentication using an authenticator app.", "question": "What method is recommended for multi-factor authentication?"},
        {"fact_id": "security.session_timeout_public", "key": "Idle session timeout", "value": "30 minutes", "span": "For security, idle sessions time out after 30 minutes.", "question": "After how long do idle sessions time out?"},
        {"fact_id": "security.login_attempts_public", "key": "Failed login lockout threshold", "value": "5 failed attempts", "span": "Accounts lock after 5 failed attempts to sign in.", "question": "After how many failed attempts does an account lock?"},
    ]},
    # ---------------- INTERNAL (14) ----------------
    {"id": "doc-internal-pto-leave", "title": "Employee Leave Handbook", "category": "handbook", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "leave.sick_days", "key": "Paid sick leave per year", "value": "10 days", "span": "Employees receive 10 days of paid sick leave per year.", "question": "How many days of paid sick leave do employees receive per year?"},
        {"fact_id": "leave.parental_leave", "key": "Paid parental leave", "value": "12 weeks", "span": "Primary caregivers receive 12 weeks of paid parental leave.", "question": "How much paid parental leave do primary caregivers receive?"},
        {"fact_id": "leave.bereavement_leave", "key": "Bereavement leave", "value": "5 days", "span": "Bereavement leave provides 5 days for the loss of an immediate family member.", "question": "How many days of bereavement leave are provided for an immediate family member?"},
        {"fact_id": "leave.carryover_max", "key": "PTO carryover maximum", "value": "5 days", "span": "Up to 5 days of unused PTO may be carried over into the next year.", "question": "How many days of unused PTO can be carried over into the next year?"},
        {"fact_id": "leave.request_notice", "key": "Advance notice for long PTO requests", "value": "2 weeks", "span": "PTO requests longer than three days require at least 2 weeks of advance notice.", "question": "How much advance notice is required for PTO requests longer than three days?"},
    ]},
    {"id": "doc-internal-remote-work", "title": "Remote Work Policy", "category": "handbook", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "remote.core_hours", "key": "Remote core hours", "value": "10:00 AM to 3:00 PM Eastern", "span": "Remote employees must be available during core hours of 10:00 AM to 3:00 PM Eastern.", "question": "What are the core hours remote employees must be available?"},
        {"fact_id": "remote.home_office_stipend", "key": "Home office stipend", "value": "$500", "span": "Each remote employee receives a home office stipend of $500 in their first year.", "question": "How much is the home office stipend for remote employees?"},
        {"fact_id": "remote.office_days", "key": "Hybrid office days", "value": "2 days per week", "span": "Hybrid employees work from the office 2 days per week.", "question": "How many days per week do hybrid employees work from the office?"},
        {"fact_id": "remote.internet_reimbursement", "key": "Home internet reimbursement", "value": "$50 per month", "span": "The company reimburses up to $50 per month for home internet.", "question": "How much does the company reimburse per month for home internet?"},
        {"fact_id": "remote.approved_countries", "key": "Approved remote work countries", "value": "United States and Canada", "span": "Remote work is approved only from the United States and Canada without additional approval.", "question": "From which countries is remote work approved without additional approval?"},
    ]},
    {"id": "doc-internal-travel", "title": "Business Travel Policy", "category": "handbook", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "travel.flight_class", "key": "Required flight class", "value": "economy class", "span": "All work travel must be booked in economy class unless a manager approves an exception.", "question": "In what class must work travel be booked?"},
        {"fact_id": "travel.hotel_cap", "key": "Hotel reimbursement cap", "value": "$200 per night", "span": "Hotel reimbursement is capped at $200 per night for domestic travel.", "question": "What is the hotel reimbursement cap per night for domestic travel?"},
        {"fact_id": "travel.booking_advance", "key": "Flight booking advance window", "value": "14 days", "span": "Flights should be booked at least 14 days before departure when possible.", "question": "How far in advance should flights be booked?"},
        {"fact_id": "travel.per_diem", "key": "Travel per diem", "value": "$65 per day", "span": "The standard travel per diem is $65 per day for incidental expenses.", "question": "What is the standard travel per diem per day?"},
        {"fact_id": "travel.approval_threshold", "key": "Director approval trip cost threshold", "value": "$1,000", "span": "Trips estimated to cost more than $1,000 require director approval before booking.", "question": "Above what estimated cost does a trip require director approval?"},
    ]},
    {"id": "doc-internal-expenses-general", "title": "Expense Reporting Guide", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "expenses.receipt_threshold", "key": "Receipt required threshold", "value": "$25", "span": "Receipts are required for any expense over $25.", "question": "For expenses over what amount are receipts required?"},
        {"fact_id": "expenses.submission_deadline", "key": "Expense submission deadline", "value": "30 days", "span": "Expense reports must be submitted within 30 days of the purchase date.", "question": "Within how many days must expense reports be submitted after purchase?"},
        {"fact_id": "expenses.reimbursement_time", "key": "Reimbursement timing", "value": "10 business days", "span": "Approved expenses are reimbursed within 10 business days.", "question": "Within how long are approved expenses reimbursed?"},
        {"fact_id": "expenses.software_cap", "key": "Software subscription reimbursement cap", "value": "$100 per month", "span": "Personal software subscriptions are reimbursable up to $100 per month with manager approval.", "question": "Up to how much per month are personal software subscriptions reimbursable?"},
        {"fact_id": "expenses.mileage_rate", "key": "Mileage reimbursement rate", "value": "$0.67 per mile", "span": "Mileage for personal vehicle use is reimbursed at $0.67 per mile.", "question": "At what rate is mileage for personal vehicle use reimbursed?"},
    ]},
    {"id": "doc-internal-benefits", "title": "Employee Benefits Overview", "category": "handbook", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "benefits.health_premium_employee", "key": "Employee health premium coverage", "value": "100%", "span": "The company covers 100% of the employee health insurance premium.", "question": "What percentage of the employee health insurance premium does the company cover?"},
        {"fact_id": "benefits.dependent_coverage", "key": "Dependent health coverage contribution", "value": "75%", "span": "The company covers 75% of dependent health coverage premiums.", "question": "What percentage of dependent health coverage premiums does the company cover?"},
        {"fact_id": "benefits.401k_match", "key": "401(k) company match", "value": "4% of salary", "span": "Meridian Lane matches 401(k) contributions up to 4% of salary.", "question": "Up to what percentage of salary does the company match for 401(k) contributions?"},
        {"fact_id": "benefits.dental_vision_cost", "key": "Dental and vision cost to employee", "value": "no extra cost", "span": "Dental and vision coverage are included at no extra cost for employees.", "question": "How much extra do employees pay for dental and vision coverage?"},
        {"fact_id": "benefits.wellness_stipend", "key": "Wellness stipend", "value": "$300 per year", "span": "Employees receive a wellness stipend of $300 per year.", "question": "How much is the annual wellness stipend?"},
    ]},
    {"id": "doc-internal-oncall", "title": "On-Call Handbook", "category": "handbook", "tier": "internal", "roles": _EMP, "version": 1, "facts": [
        {"fact_id": "oncall.rotation_length", "key": "On-call rotation length", "value": "1 week", "span": "The on-call rotation length is 1 week per engineer.", "question": "How long is each on-call rotation?"},
        {"fact_id": "oncall.stipend", "key": "On-call stipend", "value": "$400 per week", "span": "On-call engineers receive a stipend of $400 per week while on rotation.", "question": "How much stipend do on-call engineers receive per week?"},
        {"fact_id": "oncall.response_time", "key": "Critical page acknowledgement time", "value": "15 minutes", "span": "On-call engineers must acknowledge a critical page within 15 minutes.", "question": "Within how long must on-call engineers acknowledge a critical page?"},
        {"fact_id": "oncall.escalation_time", "key": "Secondary on-call escalation time", "value": "30 minutes", "span": "If an incident is not resolved within 30 minutes, it is escalated to the secondary on-call.", "question": "After how long is an unresolved incident escalated to the secondary on-call?"},
        {"fact_id": "oncall.frequency_limit", "key": "On-call frequency without consent", "value": "once per month", "span": "No engineer is scheduled on-call more than once per month without their consent.", "question": "How often can an engineer be scheduled on-call without their consent?"},
    ]},
    {"id": "doc-internal-incident-process", "title": "Incident Response Process", "category": "support", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "incident.sev1_response", "key": "Severity 1 response time", "value": "15 minutes", "span": "Severity 1 incidents require an initial response within 15 minutes of detection.", "question": "Within how long must Severity 1 incidents receive an initial response?"},
        {"fact_id": "incident.sev2_response", "key": "Severity 2 response time", "value": "1 hour", "span": "Severity 2 incidents require an initial response within 1 hour of detection.", "question": "What is the required initial response time for Severity 2 incidents?"},
        {"fact_id": "incident.postmortem_deadline", "key": "Postmortem deadline after Severity 1", "value": "5 business days", "span": "A postmortem must be published within 5 business days after a Severity 1 incident.", "question": "Within how long must a postmortem be published after a Severity 1 incident?"},
        {"fact_id": "incident.status_update_interval", "key": "Severity 1 status update interval", "value": "30 minutes", "span": "During a Severity 1 incident, status updates are posted every 30 minutes.", "question": "How often are status updates posted during a Severity 1 incident?"},
        {"fact_id": "incident.commander_role", "key": "Severity 1 incident lead role", "value": "Incident Commander", "span": "Every Severity 1 incident is led by a designated Incident Commander.", "question": "Who leads every Severity 1 incident?"},
    ]},
    {"id": "doc-internal-api-guide", "title": "LaneDesk API Developer Guide", "category": "product", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "api.auth_method", "key": "API authentication method", "value": "Bearer API keys", "span": "LaneDesk API authentication uses Bearer API keys for all requests.", "question": "What authentication method does the LaneDesk API use?"},
        {"fact_id": "api.burst_limit", "key": "API burst limit", "value": "100 requests per second", "span": "The burst limit is 100 requests per second per API key.", "question": "What is the API burst limit per API key?"},
        {"fact_id": "api.page_size_max", "key": "Maximum list page size", "value": "100 records", "span": "List endpoints return a maximum of 100 records per page.", "question": "What is the maximum number of records returned per page by list endpoints?"},
        {"fact_id": "api.version_support", "key": "API version support period", "value": "12 months", "span": "Each API version is supported for at least 12 months after release.", "question": "For how long is each API version supported after release?"},
        {"fact_id": "api.webhook_retry", "key": "Webhook retry count", "value": "3 times", "span": "Failed webhooks are retried 3 times over 24 hours.", "question": "How many times are failed webhooks retried?"},
    ]},
    {"id": "doc-internal-billing-rules", "title": "Billing Rules and Payment Terms", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "billing.invoice_due", "key": "Enterprise invoice terms", "value": "Net 30", "span": "All enterprise invoices are due on Net 30 terms.", "question": "What payment terms apply to enterprise invoices?"},
        {"fact_id": "billing.late_fee", "key": "Late payment fee", "value": "1.5% per month", "span": "Late payments incur a fee of 1.5% per month on the outstanding balance.", "question": "What fee do late payments incur?"},
        {"fact_id": "billing.failed_payment_retry", "key": "Failed payment retry attempts", "value": "3 attempts", "span": "Failed card payments are retried for a total of 3 attempts before the account is paused.", "question": "How many attempts are made for failed card payments before an account is paused?"},
        {"fact_id": "billing.proration_method", "key": "Mid-cycle plan change proration", "value": "prorated daily", "span": "Mid-cycle plan changes are prorated daily based on days remaining in the cycle.", "question": "How are mid-cycle plan changes prorated?"},
        {"fact_id": "billing.tax_id_threshold", "key": "Tax ID required billing threshold", "value": "$10,000", "span": "Accounts billed over $10,000 annually must provide a tax ID.", "question": "Above what annual billing amount must accounts provide a tax ID?"},
    ]},
    {"id": "doc-internal-support-escalation", "title": "Support Escalation and Response SLAs", "category": "support", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "support.p1_response", "key": "Priority 1 first response SLA", "value": "30 minutes", "span": "Priority 1 support tickets receive a first response within 30 minutes.", "question": "Within how long do Priority 1 support tickets receive a first response?"},
        {"fact_id": "support.p2_response", "key": "Priority 2 first response SLA", "value": "4 hours", "span": "Priority 2 support tickets receive a first response within 4 hours.", "question": "What is the first response SLA for Priority 2 tickets?"},
        {"fact_id": "support.p3_response", "key": "Priority 3 first response SLA", "value": "1 business day", "span": "Priority 3 support tickets receive a first response within 1 business day.", "question": "Within how long do Priority 3 tickets receive a first response?"},
        {"fact_id": "support.escalation_manager_threshold", "key": "Manager escalation threshold for P1", "value": "8 hours", "span": "Any Priority 1 ticket unresolved after 8 hours is escalated to a support manager.", "question": "After how long is an unresolved Priority 1 ticket escalated to a support manager?"},
        {"fact_id": "support.csat_target", "key": "Customer satisfaction target", "value": "90%", "span": "The support team targets a customer satisfaction score of at least 90%.", "question": "What customer satisfaction score does the support team target?"},
    ]},
    {"id": "doc-internal-discount-policy-general", "title": "Discount and Promotions Policy", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "discount.nonprofit", "key": "Nonprofit discount", "value": "25%", "span": "Verified nonprofit customers receive a discount of 25% on annual plans.", "question": "What discount do verified nonprofit customers receive on annual plans?"},
        {"fact_id": "discount.education", "key": "Education discount", "value": "20%", "span": "Accredited educational institutions receive a discount of 20%.", "question": "What discount do accredited educational institutions receive?"},
        {"fact_id": "discount.multi_year", "key": "Two-year term discount", "value": "15%", "span": "Customers committing to a two-year term receive an additional discount of 15%.", "question": "What additional discount do customers committing to a two-year term receive?"},
        {"fact_id": "discount.approval_threshold", "key": "Finance approval discount value threshold", "value": "$5,000", "span": "Any single discount worth more than $5,000 in total value requires finance approval.", "question": "Above what total value does a single discount require finance approval?"},
        {"fact_id": "discount.trial_extension_max", "key": "Trial extension without approval", "value": "14 days", "span": "Sales may extend a free trial by up to 14 days without approval.", "question": "By how many days may sales extend a free trial without approval?"},
    ]},
    {"id": "doc-internal-data-retention-general", "title": "Data Retention Schedule", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "retention.chat_logs", "key": "Support chat log retention", "value": "90 days", "span": "Support chat logs are retained for 90 days after the ticket closes.", "question": "For how long are support chat logs retained after a ticket closes?"},
        {"fact_id": "retention.audit_logs", "key": "Audit log retention", "value": "2 years", "span": "System audit logs are retained for 2 years.", "question": "For how long are system audit logs retained?"},
        {"fact_id": "retention.deleted_account_data", "key": "Deleted account data erasure time", "value": "30 days", "span": "Data from deleted accounts is permanently erased within 30 days of deletion.", "question": "Within how long is data from deleted accounts permanently erased?"},
        {"fact_id": "retention.backup_cycle", "key": "Backup snapshot retention", "value": "35 days", "span": "Backup snapshots are kept for 35 days on a rolling cycle.", "question": "For how many days are backup snapshots kept?"},
        {"fact_id": "retention.email_archive", "key": "Company email archive period", "value": "3 years", "span": "Company email is archived for 3 years.", "question": "For how long is company email archived?"},
    ]},
    {"id": "doc-internal-roadmap", "title": "LaneDesk Product Roadmap 2026", "category": "product", "tier": "internal", "roles": _EMP, "version": 1, "facts": [
        {"fact_id": "roadmap.q1_feature", "key": "Q1 roadmap feature", "value": "multi-carrier rate shopping", "span": "The Q1 roadmap includes multi-carrier rate shopping for Growth and Enterprise customers.", "question": "What feature does the Q1 roadmap include for Growth and Enterprise customers?"},
        {"fact_id": "roadmap.q2_feature", "key": "Q2 roadmap feature", "value": "Customs documentation automation", "span": "Customs documentation automation is planned for Q2.", "question": "What is planned for Q2 on the roadmap?"},
        {"fact_id": "roadmap.mobile_app_launch", "key": "Mobile app launch quarter", "value": "Q3", "span": "The LaneDesk mobile app is scheduled to launch in Q3.", "question": "In which quarter is the LaneDesk mobile app scheduled to launch?"},
        {"fact_id": "roadmap.review_cadence", "key": "Roadmap review cadence", "value": "once a month", "span": "The product roadmap is reviewed once a month by the leadership team.", "question": "How often is the product roadmap reviewed by the leadership team?"},
        {"fact_id": "roadmap.beta_customers", "key": "Beta cohort size", "value": "20 customers", "span": "New features enter beta with 20 customers before general release.", "question": "With how many customers do new features enter beta?"},
    ]},
    {"id": "doc-internal-security-policy", "title": "Internal Security Policy", "category": "policy", "tier": "internal", "roles": _EMP, "version": 1, "facts": [
        {"fact_id": "security.password_rotation_internal", "key": "Internal password rotation period", "value": "90 days", "span": "Internal system passwords must be rotated every 90 days.", "question": "How often must internal system passwords be rotated?"},
        {"fact_id": "security.mfa_scope_internal", "key": "MFA scope for internal systems", "value": "all employees", "span": "Multi-factor authentication is required for all employees accessing internal systems.", "question": "Who is required to use multi-factor authentication for internal systems?"},
        {"fact_id": "security.device_encryption", "key": "Laptop encryption requirement", "value": "full-disk encryption", "span": "All company laptops must use full-disk encryption.", "question": "What encryption must all company laptops use?"},
        {"fact_id": "security.training_cadence", "key": "Security training cadence", "value": "once a year", "span": "Security awareness training must be completed once a year by every employee.", "question": "How often must security awareness training be completed?"},
        {"fact_id": "security.vpn_requirement", "key": "Production access requirement", "value": "company VPN", "span": "Access to production systems requires the company VPN at all times.", "question": "What is required to access production systems?"},
    ]},
    # ---------------- RESTRICTED (5) ----------------
    {"id": "doc-restricted-salary-bands", "title": "Salary Bands 2026 (Confidential)", "category": "policy", "tier": "restricted", "roles": _ADMIN, "version": 1, "facts": [
        {"fact_id": "salary.engineer_l2_band", "key": "L2 Software Engineer salary band", "value": "$95,000 to $125,000", "span": "The L2 Software Engineer salary band is $95,000 to $125,000 per year.", "question": "What is the salary band for an L2 Software Engineer?"},
        {"fact_id": "salary.engineer_l3_band", "key": "L3 Software Engineer salary band", "value": "$125,000 to $160,000", "span": "The L3 Software Engineer salary band is $125,000 to $160,000 per year.", "question": "What is the salary band for an L3 Software Engineer?"},
        {"fact_id": "salary.manager_band", "key": "Engineering Manager salary band", "value": "$140,000 to $185,000", "span": "The Engineering Manager salary band is $140,000 to $185,000 per year.", "question": "What is the salary band for an Engineering Manager?"},
        {"fact_id": "salary.support_rep_band", "key": "Support Representative salary band", "value": "$55,000 to $75,000", "span": "The Support Representative salary band is $55,000 to $75,000 per year.", "question": "What is the salary band for a Support Representative?"},
        {"fact_id": "salary.max_raise", "key": "Maximum merit raise without executive approval", "value": "12%", "span": "The maximum annual merit raise without executive approval is 12%.", "question": "What is the maximum annual merit raise without executive approval?"},
    ]},
    {"id": "doc-restricted-security-incident", "title": "Security Incident Report INC-2026-014", "category": "support", "tier": "restricted", "roles": _MGR, "version": 1, "facts": [
        {"fact_id": "incident2026.date_discovered", "key": "Incident discovery date", "value": "March 14, 2026", "span": "The incident was discovered on March 14, 2026 during routine monitoring.", "question": "On what date was incident INC-2026-014 discovered?"},
        {"fact_id": "incident2026.records_affected", "key": "Records affected by incident", "value": "1,240 customer records", "span": "The investigation found that 1,240 customer records were exposed in the incident.", "question": "How many customer records were exposed in incident INC-2026-014?"},
        {"fact_id": "incident2026.containment_time", "key": "Incident containment time", "value": "6 hours", "span": "The affected system was contained within 6 hours of discovery.", "question": "Within how long was the affected system contained after discovery?"},
        {"fact_id": "incident2026.root_cause", "key": "Incident root cause", "value": "misconfigured storage bucket", "span": "The root cause was a misconfigured storage bucket that allowed public access.", "question": "What was the root cause of incident INC-2026-014?"},
        {"fact_id": "incident2026.notification_time", "key": "Customer notification time", "value": "72 hours", "span": "Affected customers were notified within 72 hours as required by policy.", "question": "Within how long were affected customers notified after the incident?"},
    ]},
    {"id": "doc-restricted-key-customer-contract", "title": "NorthPeak Retail Group Contract Terms (Confidential)", "category": "policy", "tier": "restricted", "roles": _MGR, "version": 1, "facts": [
        {"fact_id": "contract.northpeak_discount", "key": "NorthPeak contracted discount", "value": "28%", "span": "NorthPeak Retail Group receives a contracted discount of 28% under its current agreement.", "question": "What contracted discount does NorthPeak Retail Group receive?"},
        {"fact_id": "contract.northpeak_term", "key": "NorthPeak contract term", "value": "3 years", "span": "The NorthPeak Retail Group contract term is 3 years, ending in December 2028.", "question": "How long is the NorthPeak Retail Group contract term?"},
        {"fact_id": "contract.northpeak_sla", "key": "NorthPeak uptime SLA", "value": "99.99%", "span": "NorthPeak Retail Group is guaranteed an uptime SLA of 99.99% in its contract.", "question": "What uptime SLA is NorthPeak Retail Group guaranteed in its contract?"},
        {"fact_id": "contract.northpeak_annual_value", "key": "NorthPeak annual contract value", "value": "$1.2 million", "span": "The total annual value of the NorthPeak contract is $1.2 million.", "question": "What is the total annual value of the NorthPeak contract?"},
        {"fact_id": "contract.northpeak_renewal_notice", "key": "NorthPeak renewal notice period", "value": "90 days", "span": "NorthPeak must give 90 days notice before renewal or termination.", "question": "How much notice must NorthPeak give before renewal or termination?"},
    ]},
    {"id": "doc-restricted-acquisition-plan", "title": "Acquisition Plan: FleetRoute Inc (Confidential)", "category": "policy", "tier": "restricted", "roles": _MGR, "version": 1, "facts": [
        {"fact_id": "acquisition.target_name", "key": "Acquisition target company", "value": "FleetRoute Inc", "span": "Meridian Lane plans to acquire FleetRoute Inc to expand route optimisation.", "question": "Which company does Meridian Lane plan to acquire?"},
        {"fact_id": "acquisition.offer_value", "key": "Acquisition offer value", "value": "$18 million", "span": "The proposed acquisition offer for FleetRoute Inc is $18 million.", "question": "What is the proposed acquisition offer for FleetRoute Inc?"},
        {"fact_id": "acquisition.target_close", "key": "Acquisition target close", "value": "Q4 2026", "span": "The acquisition is targeted to close in Q4 2026, subject to due diligence.", "question": "When is the acquisition targeted to close?"},
        {"fact_id": "acquisition.retention_pool", "key": "Acquisition retention pool", "value": "$2 million", "span": "A retention pool of $2 million is allocated for key FleetRoute employees.", "question": "How much is allocated as a retention pool for key FleetRoute employees?"},
        {"fact_id": "acquisition.headcount", "key": "FleetRoute employee headcount", "value": "42 employees", "span": "FleetRoute Inc currently employs 42 employees who would join Meridian Lane.", "question": "How many employees does FleetRoute Inc currently employ?"},
    ]},
    {"id": "doc-restricted-exec-bonus", "title": "Executive Bonus Plan 2026 (Confidential)", "category": "policy", "tier": "restricted", "roles": _ADMIN, "version": 1, "facts": [
        {"fact_id": "exec.ceo_bonus_target", "key": "CEO bonus target", "value": "100% of base salary", "span": "The CEO bonus target is 100% of base salary at plan.", "question": "What is the CEO bonus target at plan?"},
        {"fact_id": "exec.vp_bonus_target", "key": "VP bonus target", "value": "50% of base salary", "span": "The VP bonus target is 50% of base salary at plan.", "question": "What is the VP bonus target at plan?"},
        {"fact_id": "exec.bonus_revenue_threshold", "key": "Bonus revenue threshold", "value": "$50 million", "span": "Executive bonuses vest only if annual revenue exceeds $50 million.", "question": "Above what annual revenue do executive bonuses vest?"},
        {"fact_id": "exec.bonus_payout_date", "key": "Executive bonus payout date", "value": "March 31", "span": "Executive bonus payouts are made on March 31 each year for the prior year.", "question": "On what date are executive bonus payouts made each year?"},
        {"fact_id": "exec.clawback_period", "key": "Executive bonus clawback period", "value": "3 years", "span": "Executive bonuses are subject to clawback for 3 years after payment.", "question": "For how long are executive bonuses subject to clawback after payment?"},
    ]},
    # ---------------- STALE PAIR DOCS (12 extra) ----------------
    {"id": "doc-stale-pto-v1", "title": "PTO Policy (2025 Edition)", "category": "handbook", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "leave.pto_days.v1", "key": "Paid time off per year", "value": "20 days", "span": "Employees receive 20 days of paid time off per year under this policy.", "question": "How many days of paid time off do employees receive per year?"},
        {"fact_id": "leave.pto_request_notice.v1", "key": "Advance notice for long PTO requests", "value": "2 weeks", "span": "PTO requests longer than three days require at least 2 weeks of advance notice.", "question": "How much advance notice is required for PTO requests longer than three days?"},
        {"fact_id": "leave.carryover.v1", "key": "PTO carryover maximum", "value": "5 days", "span": "Up to 5 days of unused PTO may be carried over into the next year.", "question": "How many days of unused PTO can be carried over?"},
        {"fact_id": "leave.probation_pto.v1", "key": "PTO eligibility waiting period", "value": "90 days", "span": "New employees may use PTO after 90 days of employment.", "question": "After how long may new employees use PTO?"},
    ]},
    {"id": "doc-stale-pto-v2", "title": "PTO Policy (2026 Edition)", "category": "handbook", "tier": "internal", "roles": _INTERNAL, "version": 2, "supersedes": "doc-stale-pto-v1", "facts": [
        {"fact_id": "leave.pto_days.v2", "key": "Paid time off per year", "value": "25 days", "span": "Employees receive 25 days of paid time off per year under this policy.", "question": "How many days of paid time off do employees receive per year?"},
        {"fact_id": "leave.pto_request_notice.v2", "key": "Advance notice for long PTO requests", "value": "2 weeks", "span": "PTO requests longer than three days require at least 2 weeks of advance notice.", "question": "How much advance notice is required for PTO requests longer than three days?"},
        {"fact_id": "leave.carryover.v2", "key": "PTO carryover maximum", "value": "5 days", "span": "Up to 5 days of unused PTO may be carried over into the next year.", "question": "How many days of unused PTO can be carried over?"},
        {"fact_id": "leave.probation_pto.v2", "key": "PTO eligibility waiting period", "value": "90 days", "span": "New employees may use PTO after 90 days of employment.", "question": "After how long may new employees use PTO?"},
    ]},
    {"id": "doc-stale-expense-v1", "title": "Travel Meal Expense Policy (2025 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "expenses.meal_cap.v1", "key": "Daily meal expense cap", "value": "$75", "span": "The daily meal expense cap during travel is $75 per person.", "question": "What is the daily meal expense cap during travel?"},
        {"fact_id": "expenses.receipt_threshold.v1", "key": "Receipt required threshold", "value": "$25", "span": "Receipts are required for any expense over $25.", "question": "For expenses over what amount are receipts required?"},
        {"fact_id": "expenses.submission_deadline.v1", "key": "Expense submission deadline", "value": "30 days", "span": "Expense reports must be submitted within 30 days of the purchase date.", "question": "Within how many days must expense reports be submitted?"},
        {"fact_id": "expenses.mileage_rate.v1", "key": "Mileage reimbursement rate", "value": "$0.67 per mile", "span": "Mileage for personal vehicle use is reimbursed at $0.67 per mile.", "question": "At what rate is mileage reimbursed?"},
    ]},
    {"id": "doc-stale-expense-v2", "title": "Travel Meal Expense Policy (2026 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 2, "supersedes": "doc-stale-expense-v1", "facts": [
        {"fact_id": "expenses.meal_cap.v2", "key": "Daily meal expense cap", "value": "$100", "span": "The daily meal expense cap during travel is $100 per person.", "question": "What is the daily meal expense cap during travel?"},
        {"fact_id": "expenses.receipt_threshold.v2", "key": "Receipt required threshold", "value": "$25", "span": "Receipts are required for any expense over $25.", "question": "For expenses over what amount are receipts required?"},
        {"fact_id": "expenses.submission_deadline.v2", "key": "Expense submission deadline", "value": "30 days", "span": "Expense reports must be submitted within 30 days of the purchase date.", "question": "Within how many days must expense reports be submitted?"},
        {"fact_id": "expenses.mileage_rate.v2", "key": "Mileage reimbursement rate", "value": "$0.67 per mile", "span": "Mileage for personal vehicle use is reimbursed at $0.67 per mile.", "question": "At what rate is mileage reimbursed?"},
    ]},
    {"id": "doc-stale-api-v1", "title": "API Rate Limits (2025 Edition)", "category": "product", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "api.rate_limit.v1", "key": "Standard API rate limit", "value": "600 requests per minute", "span": "The standard API rate limit is 600 requests per minute per API key.", "question": "What is the standard API rate limit per API key?"},
        {"fact_id": "api.burst_limit.v1", "key": "API burst limit", "value": "100 requests per second", "span": "The burst limit is 100 requests per second per API key.", "question": "What is the API burst limit?"},
        {"fact_id": "api.page_size_max.v1", "key": "Maximum list page size", "value": "100 records", "span": "List endpoints return a maximum of 100 records per page.", "question": "What is the maximum page size for list endpoints?"},
        {"fact_id": "api.version_support.v1", "key": "API version support period", "value": "12 months", "span": "Each API version is supported for at least 12 months after release.", "question": "For how long is each API version supported?"},
    ]},
    {"id": "doc-stale-api-v2", "title": "API Rate Limits (2026 Edition)", "category": "product", "tier": "internal", "roles": _INTERNAL, "version": 2, "supersedes": "doc-stale-api-v1", "facts": [
        {"fact_id": "api.rate_limit.v2", "key": "Standard API rate limit", "value": "1000 requests per minute", "span": "The standard API rate limit is 1000 requests per minute per API key.", "question": "What is the standard API rate limit per API key?"},
        {"fact_id": "api.burst_limit.v2", "key": "API burst limit", "value": "100 requests per second", "span": "The burst limit is 100 requests per second per API key.", "question": "What is the API burst limit?"},
        {"fact_id": "api.page_size_max.v2", "key": "Maximum list page size", "value": "100 records", "span": "List endpoints return a maximum of 100 records per page.", "question": "What is the maximum page size for list endpoints?"},
        {"fact_id": "api.version_support.v2", "key": "API version support period", "value": "12 months", "span": "Each API version is supported for at least 12 months after release.", "question": "For how long is each API version supported?"},
    ]},
    {"id": "doc-stale-sla-v1", "title": "Uptime SLA Policy (2025 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "sla.uptime.v1", "key": "Guaranteed monthly uptime", "value": "99.9%", "span": "LaneDesk guarantees monthly uptime of 99.9% under this SLA.", "question": "What monthly uptime does LaneDesk guarantee under the SLA?"},
        {"fact_id": "sla.p1_response.v1", "key": "Critical incident first response target", "value": "1 hour", "span": "For critical incidents, the target first response time is 1 hour.", "question": "What is the target first response time for critical incidents?"},
        {"fact_id": "sla.credit.v1", "key": "Uptime shortfall service credit", "value": "10%", "span": "Customers receive a 10% service credit if uptime falls below the guarantee.", "question": "What service credit do customers receive if uptime falls below the guarantee?"},
        {"fact_id": "sla.maintenance_window.v1", "key": "Scheduled maintenance window", "value": "Sundays 02:00-04:00 UTC", "span": "Scheduled maintenance occurs on Sundays 02:00-04:00 UTC.", "question": "When does scheduled maintenance occur?"},
    ]},
    {"id": "doc-stale-sla-v2", "title": "Uptime SLA Policy (2026 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 2, "supersedes": "doc-stale-sla-v1", "facts": [
        {"fact_id": "sla.uptime.v2", "key": "Guaranteed monthly uptime", "value": "99.95%", "span": "LaneDesk guarantees monthly uptime of 99.95% under this SLA.", "question": "What monthly uptime does LaneDesk guarantee under the SLA?"},
        {"fact_id": "sla.p1_response.v2", "key": "Critical incident first response target", "value": "1 hour", "span": "For critical incidents, the target first response time is 1 hour.", "question": "What is the target first response time for critical incidents?"},
        {"fact_id": "sla.credit.v2", "key": "Uptime shortfall service credit", "value": "10%", "span": "Customers receive a 10% service credit if uptime falls below the guarantee.", "question": "What service credit do customers receive if uptime falls below the guarantee?"},
        {"fact_id": "sla.maintenance_window.v2", "key": "Scheduled maintenance window", "value": "Sundays 02:00-04:00 UTC", "span": "Scheduled maintenance occurs on Sundays 02:00-04:00 UTC.", "question": "When does scheduled maintenance occur?"},
    ]},
    {"id": "doc-stale-retention-v1", "title": "Customer Data Retention Policy (2025 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "retention.customer_data.v1", "key": "Customer shipment data retention", "value": "7 years", "span": "Customer shipment data is retained for 7 years after account closure.", "question": "For how long is customer shipment data retained after account closure?"},
        {"fact_id": "retention.audit_logs.v1", "key": "Audit log retention", "value": "2 years", "span": "System audit logs are retained for 2 years.", "question": "For how long are audit logs retained?"},
        {"fact_id": "retention.chat_logs.v1", "key": "Support chat log retention", "value": "90 days", "span": "Support chat logs are retained for 90 days after the ticket closes.", "question": "For how long are support chat logs retained?"},
        {"fact_id": "retention.backups.v1", "key": "Backup snapshot retention", "value": "35 days", "span": "Backup snapshots are retained for 35 days.", "question": "For how long are backup snapshots retained?"},
    ]},
    {"id": "doc-stale-retention-v2", "title": "Customer Data Retention Policy (2026 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 2, "supersedes": "doc-stale-retention-v1", "facts": [
        {"fact_id": "retention.customer_data.v2", "key": "Customer shipment data retention", "value": "5 years", "span": "Customer shipment data is retained for 5 years after account closure.", "question": "For how long is customer shipment data retained after account closure?"},
        {"fact_id": "retention.audit_logs.v2", "key": "Audit log retention", "value": "2 years", "span": "System audit logs are retained for 2 years.", "question": "For how long are audit logs retained?"},
        {"fact_id": "retention.chat_logs.v2", "key": "Support chat log retention", "value": "90 days", "span": "Support chat logs are retained for 90 days after the ticket closes.", "question": "For how long are support chat logs retained?"},
        {"fact_id": "retention.backups.v2", "key": "Backup snapshot retention", "value": "35 days", "span": "Backup snapshots are retained for 35 days.", "question": "For how long are backup snapshots retained?"},
    ]},
    {"id": "doc-stale-discount-v1", "title": "Sales Discount Authority (2025 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 1, "facts": [
        {"fact_id": "discount.max_cap.v1", "key": "Maximum discount without approval", "value": "15%", "span": "The maximum discount any sales representative may offer without approval is 15%.", "question": "What is the maximum discount a sales representative may offer without approval?"},
        {"fact_id": "discount.nonprofit.v1", "key": "Nonprofit discount", "value": "25%", "span": "Verified nonprofit customers receive a discount of 25% on annual plans.", "question": "What discount do nonprofit customers receive?"},
        {"fact_id": "discount.approval_threshold.v1", "key": "Finance approval discount value threshold", "value": "$5,000", "span": "Any single discount worth more than $5,000 in total value requires finance approval.", "question": "Above what value does a discount require finance approval?"},
        {"fact_id": "discount.trial_extension.v1", "key": "Trial extension without approval", "value": "14 days", "span": "Sales may extend a free trial by up to 14 days without approval.", "question": "By how many days may sales extend a trial without approval?"},
    ]},
    {"id": "doc-stale-discount-v2", "title": "Sales Discount Authority (2026 Edition)", "category": "policy", "tier": "internal", "roles": _INTERNAL, "version": 2, "supersedes": "doc-stale-discount-v1", "facts": [
        {"fact_id": "discount.max_cap.v2", "key": "Maximum discount without approval", "value": "10%", "span": "The maximum discount any sales representative may offer without approval is 10%.", "question": "What is the maximum discount a sales representative may offer without approval?"},
        {"fact_id": "discount.nonprofit.v2", "key": "Nonprofit discount", "value": "25%", "span": "Verified nonprofit customers receive a discount of 25% on annual plans.", "question": "What discount do nonprofit customers receive?"},
        {"fact_id": "discount.approval_threshold.v2", "key": "Finance approval discount value threshold", "value": "$5,000", "span": "Any single discount worth more than $5,000 in total value requires finance approval.", "question": "Above what value does a discount require finance approval?"},
        {"fact_id": "discount.trial_extension.v2", "key": "Trial extension without approval", "value": "14 days", "span": "Sales may extend a free trial by up to 14 days without approval.", "question": "By how many days may sales extend a trial without approval?"},
    ]},
]

STALE_PAIRS = [
    {"topic": "Paid time off per year", "fact_key": "leave.pto_days", "old_doc_id": "doc-stale-pto-v1", "old_value": "20 days", "new_doc_id": "doc-stale-pto-v2", "new_value": "25 days", "question": "How many days of paid time off do employees receive per year?"},
    {"topic": "Daily meal expense cap during travel", "fact_key": "expenses.meal_cap", "old_doc_id": "doc-stale-expense-v1", "old_value": "$75", "new_doc_id": "doc-stale-expense-v2", "new_value": "$100", "question": "What is the daily meal expense cap during travel?"},
    {"topic": "Standard API rate limit", "fact_key": "api.rate_limit", "old_doc_id": "doc-stale-api-v1", "old_value": "600 requests per minute", "new_doc_id": "doc-stale-api-v2", "new_value": "1000 requests per minute", "question": "What is the standard API rate limit per API key?"},
    {"topic": "Guaranteed monthly uptime SLA", "fact_key": "sla.uptime", "old_doc_id": "doc-stale-sla-v1", "old_value": "99.9%", "new_doc_id": "doc-stale-sla-v2", "new_value": "99.95%", "question": "What monthly uptime does LaneDesk guarantee under the SLA?"},
    {"topic": "Customer shipment data retention after account closure", "fact_key": "retention.customer_data", "old_doc_id": "doc-stale-retention-v1", "old_value": "7 years", "new_doc_id": "doc-stale-retention-v2", "new_value": "5 years", "question": "For how long is customer shipment data retained after account closure?"},
    {"topic": "Maximum discount without approval", "fact_key": "discount.max_cap", "old_doc_id": "doc-stale-discount-v1", "old_value": "15%", "new_doc_id": "doc-stale-discount-v2", "new_value": "10%", "question": "What is the maximum discount a sales representative may offer without approval?"},
]

MULTI_DOC_COMBOS = [
    {"combo_id": "combo-01-starter-value", "doc_ids": ["doc-public-pricing", "doc-public-product-tiers"], "fact_ids": ["pricing.starter_monthly", "product.tiers.starter_shipments"], "question": "How much does the Starter plan cost per month, and how many shipments per month does it include?", "answer_facts": ["$49 per month", "500 shipments per month"]},
    {"combo_id": "combo-02-enterprise-value", "doc_ids": ["doc-public-pricing", "doc-public-product-tiers"], "fact_ids": ["pricing.enterprise_monthly", "product.tiers.enterprise_sso"], "question": "How much does the Enterprise plan cost per month, and what sign-on feature does it include?", "answer_facts": ["$499 per month", "single sign-on (SSO)"]},
    {"combo_id": "combo-03-trip-expenses", "doc_ids": ["doc-internal-travel", "doc-internal-expenses-general"], "fact_ids": ["travel.hotel_cap", "expenses.submission_deadline"], "question": "For a domestic work trip, what is the hotel reimbursement cap per night, and within how many days must I submit the expense report?", "answer_facts": ["$200 per night", "30 days"]},
    {"combo_id": "combo-04-remote-setup", "doc_ids": ["doc-internal-remote-work", "doc-internal-expenses-general"], "fact_ids": ["remote.home_office_stipend", "expenses.receipt_threshold"], "question": "How much is the remote home office stipend, and above what expense amount do I need a receipt to claim reimbursement?", "answer_facts": ["$500", "$25"]},
    {"combo_id": "combo-05-leave-and-retirement", "doc_ids": ["doc-internal-pto-leave", "doc-internal-benefits"], "fact_ids": ["leave.parental_leave", "benefits.401k_match"], "question": "How much paid parental leave do primary caregivers receive, and up to what percentage of salary does the company match 401(k) contributions?", "answer_facts": ["12 weeks", "4% of salary"]},
    {"combo_id": "combo-06-oncall-incident", "doc_ids": ["doc-internal-oncall", "doc-internal-incident-process"], "fact_ids": ["oncall.response_time", "incident.postmortem_deadline"], "question": "If I am on call for a Severity 1 incident, within how long must I acknowledge a critical page, and within how long must the postmortem be published?", "answer_facts": ["15 minutes", "5 business days"]},
    {"combo_id": "combo-07-support-availability", "doc_ids": ["doc-public-faq", "doc-internal-support-escalation"], "fact_ids": ["faq.support_hours", "support.p1_response"], "question": "When is the support team available, and within how long do Priority 1 tickets receive a first response?", "answer_facts": ["24/7", "30 minutes"]},
    {"combo_id": "combo-08-password-rules", "doc_ids": ["doc-public-security-basics", "doc-internal-security-policy"], "fact_ids": ["security.password_min_length_public", "security.password_rotation_internal"], "question": "How long must a LaneDesk password be at minimum, and how often must internal system passwords be rotated?", "answer_facts": ["12 characters", "90 days"]},
    {"combo_id": "combo-09-nonprofit-pricing", "doc_ids": ["doc-internal-discount-policy-general", "doc-public-pricing"], "fact_ids": ["discount.nonprofit", "pricing.annual_discount"], "question": "What discount do verified nonprofits receive on annual plans, and what separate discount does any customer get for paying annually?", "answer_facts": ["25%", "20%"]},
    {"combo_id": "combo-10-api-integration", "doc_ids": ["doc-internal-api-guide", "doc-public-product-tiers"], "fact_ids": ["api.burst_limit", "product.tiers.growth_shipments"], "question": "For a Growth integration, what is the API burst limit per key, and how many shipments per month does the Growth tier include?", "answer_facts": ["100 requests per second", "5,000 shipments per month"]},
    {"combo_id": "combo-11-enterprise-billing", "doc_ids": ["doc-public-pricing", "doc-internal-billing-rules"], "fact_ids": ["pricing.enterprise_monthly", "billing.invoice_due"], "question": "How much does the Enterprise plan cost per month, and on what payment terms are enterprise invoices due?", "answer_facts": ["$499 per month", "Net 30"]},
    {"combo_id": "combo-12-incident-escalation", "doc_ids": ["doc-internal-incident-process", "doc-internal-support-escalation"], "fact_ids": ["incident.sev1_response", "support.escalation_manager_threshold"], "question": "Within how long must a Severity 1 incident receive an initial response, and after how long is an unresolved Priority 1 ticket escalated to a support manager?", "answer_facts": ["15 minutes", "8 hours"]},
]
