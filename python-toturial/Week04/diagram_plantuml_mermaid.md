@startuml
left to right direction

actor Patient
actor Scheduler
actor Doctor
actor Clerk

rectangle "Clinic" {
  usecase "Cancel appointment" as UC_Cancel
  usecase "Make appointment" as UC_Make
  usecase "Request medication" as UC_Request
  usecase "Handle bill" as UC_Bill
  usecase "Check patient record" as UC_Check
  usecase "Defer payment" as UC_Defer
  usecase "Credit card" as UC_Card
}

' Actor associations
Patient -- UC_Cancel
Patient -- UC_Make
Patient -- UC_Request
Patient -- UC_Bill

Scheduler -- UC_Cancel
Scheduler -- UC_Make

Doctor -- UC_Request

Clerk -- UC_Bill

' Include relationships (base -> included)
UC_Make ..> UC_Check : <<include>>
UC_Request ..> UC_Check : <<include>>

' Extend relationships (extending -> base)
UC_Defer ..> UC_Bill : <<extend>>
UC_Card ..> UC_Bill : <<extend>>
@enduml
