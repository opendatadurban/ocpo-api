from typing import List, Optional

from sqlalchemy import Column, Double, ForeignKeyConstraint, PrimaryKeyConstraint, String, Table
from sqlalchemy.orm import Mapped, declarative_base, mapped_column, relationship
from sqlalchemy.orm.base import Mapped
from app.models.db import SQLBase

Base = declarative_base()
metadata = Base.metadata


t_COLUMN_LABEL = Table(
    'COLUMN_LABEL', metadata,
    Column('TABLENAME', String(128), nullable=False),
    Column('COLUMNNAME', String(128), nullable=False),
    Column('LABEL', String(128), nullable=False)
)


class CGEOGTYPE(SQLBase):
    __tablename__ = 'C_GEO_GTYPE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_GEO_GTYPE_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(50), nullable=False)


class CGEOPROVINCE(SQLBase):
    __tablename__ = 'C_GEO_PROVINCE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_GEO_PROVINCE_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(50))

    C_GEO_DISTRICT: Mapped[List['CGEODISTRICT']] = relationship('CGEODISTRICT', uselist=True, back_populates='C_GEO_PROVINCE')


class CHOUSEDERHHHPOP(SQLBase):
    __tablename__ = 'C_HOUSE_DERH_HHPOP'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_DERH_HHPOP_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(50), nullable=False)

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_DERH_HHPOP')


class CHOUSEDERHHHSEX(SQLBase):
    __tablename__ = 'C_HOUSE_DERH_HHSEX'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_DERH_HHSEX_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(20), nullable=False)

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_DERH_HHSEX')


class CHOUSEDERHHSIZE(SQLBase):
    __tablename__ = 'C_HOUSE_DERH_HSIZE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_DERH_HSIZE_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(50))
    Sort = mapped_column(Double(53))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_DERH_HSIZE')


class CHOUSEH02MAINDWELLING(SQLBase):
    __tablename__ = 'C_HOUSE_H02_MAINDWELLING'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H02_MAINDWELLING_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H02_MAINDWELLING')


class CHOUSEH03TENURE(SQLBase):
    __tablename__ = 'C_HOUSE_H03_TENURE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H03_TENURE_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H03_TENURE')


class CHOUSEH05WATERPIPED(SQLBase):
    __tablename__ = 'C_HOUSE_H05_WATERPIPED'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H05_WATERPIPED_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H05_WATERPIPED')


class CHOUSEH06WATERSOURCE(SQLBase):
    __tablename__ = 'C_HOUSE_H06_WATERSOURCE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H06_WATERSOURCE_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H06_WATERSOURCE')


class CHOUSEH08TOILET(SQLBase):
    __tablename__ = 'C_HOUSE_H08_TOILET'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H08_TOILET_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H08_TOILET')


class CHOUSEH09ENERGYCOOKING(SQLBase):
    __tablename__ = 'C_HOUSE_H09_ENERGY_COOKING'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H09_ENERGY_COOKING_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H09_ENERGY_COOKING')


class CHOUSEH10ENERGYLIGHTING(SQLBase):
    __tablename__ = 'C_HOUSE_H10_ENERGY_LIGHTING'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H10_ENERGY_LIGHTING_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H10_ENERGY_LIGHTING')


class CHOUSEH11REFUSE(SQLBase):
    __tablename__ = 'C_HOUSE_H11_REFUSE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_HOUSE_H11_REFUSE_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_HOUSE_H11_REFUSE')


class CPERSONP02SEX(SQLBase):
    __tablename__ = 'C_PERSON_P02_SEX'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P02_SEX_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P02_SEX')


class CPERSONP04AGE(SQLBase):
    __tablename__ = 'C_PERSON_P04_AGE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P04_AGE_pkey'),
    )

    Code = mapped_column(String(3))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P04_AGE')


class CPERSONP07APOPGROUP(SQLBase):
    __tablename__ = 'C_PERSON_P07A_POP_GROUP'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P07A_POP_GROUP_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P07A_POP_GROUP')


class CPERSONP19ECDATTENDANCE(SQLBase):
    __tablename__ = 'C_PERSON_P19_ECD_ATTENDANCE'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P19_ECD_ATTENDANCE_pkey'),
    )

    Code = mapped_column(String(1))
    Name = mapped_column(String(255))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P19_ECD_ATTENDANCE')


class CPERSONP20EDUINST(SQLBase):
    __tablename__ = 'C_PERSON_P20_EDUINST'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P20_EDUINST_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P20_EDUINST')


class CPERSONP21EDULEVEL(SQLBase):
    __tablename__ = 'C_PERSON_P21_EDULEVEL'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P21_EDULEVEL_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P21_EDULEVEL')


class CPERSONP22EDUFIELD(SQLBase):
    __tablename__ = 'C_PERSON_P22_EDUFIELD'
    __table_args__ = (
        PrimaryKeyConstraint('Code', name='C_PERSON_P22_EDUFIELD_pkey'),
    )

    Code = mapped_column(String(2))
    Name = mapped_column(String(255))
    Sort = mapped_column(Double(53))

    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_PERSON_P22_EDUFIELD')


t_MEASURES = Table(
    'MEASURES', metadata,
    Column('COLUMNNAME', String(128), nullable=False),
    Column('TABLENAME', String(128), nullable=False)
)


class CGEODISTRICT(SQLBase):
    __tablename__ = 'C_GEO_DISTRICT'
    __table_args__ = (
        ForeignKeyConstraint(['Prov'], ['C_GEO_PROVINCE.Code'], name='FK_C_GEO_DISTRICT_C_GEO_PROVINCE'),
        PrimaryKeyConstraint('Code', name='C_GEO_DISTRICT_pkey')
    )

    Code = mapped_column(String(4))
    Name = mapped_column(String(50))
    Prov = mapped_column(String(1))

    C_GEO_PROVINCE: Mapped[Optional['CGEOPROVINCE']] = relationship('CGEOPROVINCE', back_populates='C_GEO_DISTRICT')
    C_GEO_MUNIC: Mapped[List['CGEOMUNIC']] = relationship('CGEOMUNIC', uselist=True, back_populates='C_GEO_DISTRICT')


class CGEOMUNIC(SQLBase):
    __tablename__ = 'C_GEO_MUNIC'
    __table_args__ = (
        ForeignKeyConstraint(['District'], ['C_GEO_DISTRICT.Code'], name='FK_C_GEO_MUNIC_C_GEO_DISTRICT'),
        PrimaryKeyConstraint('Code', name='C_GEO_MUNIC_pkey')
    )

    Code = mapped_column(String(6))
    Name = mapped_column(String(50))
    District = mapped_column(String(4))

    C_GEO_DISTRICT: Mapped[Optional['CGEODISTRICT']] = relationship('CGEODISTRICT', back_populates='C_GEO_MUNIC')
    Fact_Education_Munic: Mapped[List['FactEducationMunic']] = relationship('FactEducationMunic', uselist=True, back_populates='C_GEO_MUNIC')
    Fact_Household_Services_Munic: Mapped[List['FactHouseholdServicesMunic']] = relationship('FactHouseholdServicesMunic', uselist=True, back_populates='C_GEO_MUNIC')


class FactEducationMunic(SQLBase):
    __tablename__ = 'Fact_Education_Munic'
    __table_args__ = (
        ForeignKeyConstraint(['MUNICIPALITY'], ['C_GEO_MUNIC.Code'], name='FK_Fact_Education_Munic_C_Geo_Munic'),
        ForeignKeyConstraint(['P02_SEX'], ['C_PERSON_P02_SEX.Code'], name='FK_Fact_Education_Munic_C_Person_P02_Sex'),
        ForeignKeyConstraint(['P04_AGE'], ['C_PERSON_P04_AGE.Code'], name='FK_Fact_Education_Munic_C_Person_P04_Age'),
        ForeignKeyConstraint(['P07A_POP_GROUP'], ['C_PERSON_P07A_POP_GROUP.Code'], name='FK_Fact_Education_Munic_C_Person_P07A_Pop_Group'),
        ForeignKeyConstraint(['P19_ECD_ATTENDANCE'], ['C_PERSON_P19_ECD_ATTENDANCE.Code'], name='FK_Fact_Education_Munic_C_Person_P19_ECD_Attendance'),
        ForeignKeyConstraint(['P20_EDUINST'], ['C_PERSON_P20_EDUINST.Code'], name='FK_Fact_Education_Munic_C_Person_P20_EduInst'),
        ForeignKeyConstraint(['P21_EDULEVEL'], ['C_PERSON_P21_EDULEVEL.Code'], name='FK_Fact_Education_Munic_C_Person_P21_EduLevel'),
        ForeignKeyConstraint(['P22_EDUFIELD'], ['C_PERSON_P22_EDUFIELD.Code'], name='FK_Fact_Education_Munic_C_Person_P22_EduField'),
        PrimaryKeyConstraint('Seq', name='Fact_Education_Munic_pkey')
    )

    Seq = mapped_column(String(8))
    MUNICIPALITY = mapped_column(String(6))
    P02_SEX = mapped_column(String(1))
    P04_AGE = mapped_column(String(3))
    P07A_POP_GROUP = mapped_column(String(1))
    P19_ECD_ATTENDANCE = mapped_column(String(1))
    P20_EDUINST = mapped_column(String(2))
    P21_EDULEVEL = mapped_column(String(2))
    P22_EDUFIELD = mapped_column(String(2))
    POPULATION = mapped_column(Double(53))

    C_GEO_MUNIC: Mapped[Optional['CGEOMUNIC']] = relationship('CGEOMUNIC', back_populates='Fact_Education_Munic')
    C_PERSON_P02_SEX: Mapped[Optional['CPERSONP02SEX']] = relationship('CPERSONP02SEX', back_populates='Fact_Education_Munic')
    C_PERSON_P04_AGE: Mapped[Optional['CPERSONP04AGE']] = relationship('CPERSONP04AGE', back_populates='Fact_Education_Munic')
    C_PERSON_P07A_POP_GROUP: Mapped[Optional['CPERSONP07APOPGROUP']] = relationship('CPERSONP07APOPGROUP', back_populates='Fact_Education_Munic')
    C_PERSON_P19_ECD_ATTENDANCE: Mapped[Optional['CPERSONP19ECDATTENDANCE']] = relationship('CPERSONP19ECDATTENDANCE', back_populates='Fact_Education_Munic')
    C_PERSON_P20_EDUINST: Mapped[Optional['CPERSONP20EDUINST']] = relationship('CPERSONP20EDUINST', back_populates='Fact_Education_Munic')
    C_PERSON_P21_EDULEVEL: Mapped[Optional['CPERSONP21EDULEVEL']] = relationship('CPERSONP21EDULEVEL', back_populates='Fact_Education_Munic')
    C_PERSON_P22_EDUFIELD: Mapped[Optional['CPERSONP22EDUFIELD']] = relationship('CPERSONP22EDUFIELD', back_populates='Fact_Education_Munic')


class FactHouseholdServicesMunic(SQLBase):
    __tablename__ = 'Fact_Household_Services_Munic'
    __table_args__ = (
        ForeignKeyConstraint(['DERH_HHPOP'], ['C_HOUSE_DERH_HHPOP.Code'], name='FK_Fact_Household_Services_Munic_C_House_DERH_HHPop'),
        ForeignKeyConstraint(['DERH_HHSEX'], ['C_HOUSE_DERH_HHSEX.Code'], name='FK_Fact_Household_Services_Munic_C_House_DERH_HHSex'),
        ForeignKeyConstraint(['DERH_HSIZE'], ['C_HOUSE_DERH_HSIZE.Code'], name='FK_Fact_Household_Services_Munic_C_House_DERH_HSize'),
        ForeignKeyConstraint(['H02_MAINDWELLING'], ['C_HOUSE_H02_MAINDWELLING.Code'], name='FK_Fact_Household_Services_Munic_C_House_H02_MainDwelling'),
        ForeignKeyConstraint(['H03_TENURE'], ['C_HOUSE_H03_TENURE.Code'], name='FK_Fact_Household_Services_Munic_C_House_H03_Tenure'),
        ForeignKeyConstraint(['H05_WATERPIPED'], ['C_HOUSE_H05_WATERPIPED.Code'], name='FK_Fact_Household_Services_Munic_C_House_H05_WaterPiped'),
        ForeignKeyConstraint(['H06_WATERSOURCE'], ['C_HOUSE_H06_WATERSOURCE.Code'], name='FK_Fact_Household_Services_Munic_C_House_H06_WaterSource'),
        ForeignKeyConstraint(['H08_TOILET'], ['C_HOUSE_H08_TOILET.Code'], name='FK_Fact_Household_Services_Munic_C_House_H08_Toilet'),
        ForeignKeyConstraint(['H09_ENERGY_COOKING'], ['C_HOUSE_H09_ENERGY_COOKING.Code'], name='FK_Fact_Household_Services_Munic_C_House_H09_Energy_Cooking'),
        ForeignKeyConstraint(['H10_ENERGY_LIGHTING'], ['C_HOUSE_H10_ENERGY_LIGHTING.Code'], name='FK_Fact_Household_Services_Munic_C_House_H10_Energy_Lighting'),
        ForeignKeyConstraint(['H11_REFUSE'], ['C_HOUSE_H11_REFUSE.Code'], name='FK_Fact_Household_Services_Munic_C_House_H11_Refuse'),
        ForeignKeyConstraint(['MUNICIPALITY'], ['C_GEO_MUNIC.Code'], name='FK_Fact_Household_Services_Munic_C_Geo_Munic'),
        PrimaryKeyConstraint('Seq', name='Fact_Household_Services_Munic_pkey')
    )

    Seq = mapped_column(String(8))
    MUNICIPALITY = mapped_column(String(6))
    DERH_HHSEX = mapped_column(String(1))
    DERH_HHPOP = mapped_column(String(1))
    DERH_HSIZE = mapped_column(String(2))
    H02_MAINDWELLING = mapped_column(String(2))
    H03_TENURE = mapped_column(String(1))
    H05_WATERPIPED = mapped_column(String(1))
    H06_WATERSOURCE = mapped_column(String(2))
    H08_TOILET = mapped_column(String(2))
    H09_ENERGY_COOKING = mapped_column(String(2))
    H10_ENERGY_LIGHTING = mapped_column(String(1))
    H11_REFUSE = mapped_column(String(1))
    HH_Population = mapped_column(Double(53))

    C_HOUSE_DERH_HHPOP: Mapped[Optional['CHOUSEDERHHHPOP']] = relationship('CHOUSEDERHHHPOP', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_DERH_HHSEX: Mapped[Optional['CHOUSEDERHHHSEX']] = relationship('CHOUSEDERHHHSEX', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_DERH_HSIZE: Mapped[Optional['CHOUSEDERHHSIZE']] = relationship('CHOUSEDERHHSIZE', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H02_MAINDWELLING: Mapped[Optional['CHOUSEH02MAINDWELLING']] = relationship('CHOUSEH02MAINDWELLING', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H03_TENURE: Mapped[Optional['CHOUSEH03TENURE']] = relationship('CHOUSEH03TENURE', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H05_WATERPIPED: Mapped[Optional['CHOUSEH05WATERPIPED']] = relationship('CHOUSEH05WATERPIPED', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H06_WATERSOURCE: Mapped[Optional['CHOUSEH06WATERSOURCE']] = relationship('CHOUSEH06WATERSOURCE', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H08_TOILET: Mapped[Optional['CHOUSEH08TOILET']] = relationship('CHOUSEH08TOILET', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H09_ENERGY_COOKING: Mapped[Optional['CHOUSEH09ENERGYCOOKING']] = relationship('CHOUSEH09ENERGYCOOKING', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H10_ENERGY_LIGHTING: Mapped[Optional['CHOUSEH10ENERGYLIGHTING']] = relationship('CHOUSEH10ENERGYLIGHTING', back_populates='Fact_Household_Services_Munic')
    C_HOUSE_H11_REFUSE: Mapped[Optional['CHOUSEH11REFUSE']] = relationship('CHOUSEH11REFUSE', back_populates='Fact_Household_Services_Munic')
    C_GEO_MUNIC: Mapped[Optional['CGEOMUNIC']] = relationship('CGEOMUNIC', back_populates='Fact_Household_Services_Munic')
