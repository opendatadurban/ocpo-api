Create models, schemas for the following tables:

### Directors
[
  "DirectorIDType": "South African Identification Number",
  "IdentificationNumber": "8009295046083",
  "DirectorName": "John",
  "DirectorSurname": "Doe",
  "DirectorGender": "Male",
  "EthnicGroupCode": "Black",
  "OwnershipPercentage": 100.00,
  "SupplierNumber": "MAAA01234567890",
  "SupplierName": John Dorys,
  "Email": john.doe@example.com,
  "CellphoneNumber": 076 123 4567,
  "WebsiteAddress": https://www.example.com,
  "GovernmentEmployee": false
]

### CSD Suppliers
[
  "SupplierNumber": "MAAA01234567890",
  "SupplierType": string,
  "SupplierName": "John Dorys",
  "CSDSupplierNumber": "1234567890",
  "BankAcctNum": "1234567890",
  "CSDSupplierNumberSource": "CSD Legal Name 20"
]

### Supplier Bank Account
[
  "SupplierNumber": "MAAA01234567890",
  "BankAccountID": "1234567890",
  "IsPreferredAccount": false,
  "IsActive": true,
  "IsForeignBankAccount": false,
  "AccountHolder": "John Dorys",
  "BankAccountTypeCode": "Bank Account",
  "BankName": "Bank of RSA",
  "BankCode": "1234567890",
  "BranchName": "Branch 1",
  "BranchNumber": "1234567890",
  "AccountNumber": "1234567890",
]

### BAS SPEND
[
  "DeptCode": "D52",
  "PostMonth": "202504",
  "TotalTransAmount": 9862.00,
  "DisbursementDate": "2025-04-11",
  "DisbursementPostDate": "2025-04-15",
  "FiscalYear": "2026",
  "FiscalPeriod": "1",
  "ItemParentLvl3Descr": "GOODS AND SERVICES",
  "CSDSupplierNumber": "MAAA0000293",
]

### Directors
DirectorIDType |	IdentificationNumber |	DirectorName |	DirectorSurname |	DirectorGender |	EthnicGroupCode |	OwnershipPercentage |	SupplierNumber |	SupplierName |	Email |	CellphoneNumber |	WebsiteAddress |	GovernmentEmployee
South African Identification Number	8306296668089	TSHENUWANI GODFREY	MULAUDZI	M	B	100.00	MAAA1157256	CROSSKITE PROJECTS	crosskitesale@gmail.com	076 257 0826	NULL	0

### CSD Suppliers
InstallationID |	ExtSupplierNumber |	ExtSupplierType |	ExtSupplierName |	ExtCSDSupplierNumber |	BankAcctNum |	CSDSupplierNumber |	CSDSupplierNumberSource 
60090	351276	NULL	MATSEA                          	NULL	251765350      	NULL	NULL

### Supplier Bank Account
SupplierNumber| 	BankAccountID| 	IsPreferredAccount| 	IsActive| 	IsForeignBankAccount| 	AccountHolder| 	BankAccountTypeCode| 	BankName| 	BankCode| 	BranchName| 	BranchNumber| 	AccountNumber| 	BankAccountStatusCode| 	BankAccountVerificationDate| 	AddressLine1| 	AddressLine2| 	CountryCode| 	ZipCode| 	FirstName| 	Initials| 	LastName| 	Title| 	IsIdentifierLinkedAtBank| 	IsSharedFundingAccount| 	Field1| 	Field2| 	Field3| 	CreatedDate| 	EditDate| 	SCD_StartDate| 	SCD_EndDate	SCD_CurrentFlag| 
MAAA0189844	1745860	0	1	0	NULL	NULL	NULL	NULL	NULL	NULL	NULL	1	1900-01-01 00:00:00	NULL	NULL	NULL	NULL	NULL	NULL	NULL	NULL	NULL	NULL	FuturePlaceHolder	FuturePlaceHolder	FuturePlaceHolder	2025-09-22 14:58:22.360	2025-09-22 14:58:22.360	2025-09-23 00:59:50.150	2025-09-25 01:12:58.150	0

### OwnerNonNatural
SupplierNumber |	OwnershipNonNaturalID |	LegalName |	TradingName |	SharesInterestPercentage |	IsActive |	CreatedDate |	EditDate	SCD_StartDate |	SCD_EndDate	SCD_CurrentFlag |
MAAA0000001	3724	AKHA BLACK ECONOMIC EMPOWERMENT TRUST	NULL	30.0000000000	1	2017-05-17 15:07:57.820	2025-01-13 15:28:43.683	2025-01-13 15:28:43.683	NULL	1SupplierNumber	OwnershipNonNaturalID	LegalName	TradingName	SharesInterestPercentage	IsActive	CreatedDate	EditDate	SCD_StartDate	SCD_EndDate	SCD_CurrentFlag

### BAS SPEND
InstallationID	DeptCode	PostMonth	FiscalYear	FiscalPeriod	ItemParentLvl3Descr	ItemParentLvl4Descr	ItemPostLvlDescr	TotalTransAmount	DisbursementNum	ExtSupplierNumber	BankNameCode	BankBranchNum	BankAcctNum	DisbursementDate	DisbursementPostDate	CSDSupplierNumber	CSDSupplierNumberSource	SupplierName	ExtSupplierType	Turnover	OwnershipCompleted	GovernmentEmployee	SupplierType	SupplierSubType	Country	IndustryNameParent	IndustryNameChild	SACompanyNumber	BlackOwnership	BlackWomanOwnership	BlackDisabled	BlackLivingInRuralAreas	BlackLivingInTownships	BlackMilitaryVeterans	BlackYouth	CertificateType	StatusLevel
70089	D52	202504	2026	1	GOODS AND SERVICES              	TRAINING & DEVELOPMENT          	TRAIN & DEV:EMPLOYEES           	9862.00	134	494108	NEDB  	198765	1497217709     	NULL	NULL	MAAA0000293    	NULL	PRO-ACTIVE PUBLIC SERVICES COLLE	CSDSUP	2 QSE (R10M - R50M)	NULL	NULL	CIPC Company	Private Company (Pty)(Ltd)	South Africa	Education	Education	1993/004687/07	51.00	10.00	10.00	0.00	0.00	0.00	0.00	Sworn Affidavit	Not provided