-- ==========================
-- DATABASE STRUCTURE: AFI SYSTEM
-- ==========================

-- ADMINISTRATORS
CREATE TABLE IF NOT EXISTS Administrator (
    id_admin INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);

-- CAREERS
CREATE TABLE IF NOT EXISTS Career (
    id_career INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    semesters_duration INTEGER NOT NULL
);

-- STUDENTS
CREATE TABLE IF NOT EXISTS Student (
    enrollment INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    id_career INTEGER NOT NULL,
    FOREIGN KEY (id_career) REFERENCES Career(id_career)
);

-- AFI ACTIVITIES
CREATE TABLE IF NOT EXISTS AFI (
    id_afi INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    date TEXT,
    place TEXT,
    type TEXT CHECK(type IN ('Cultural', 'Deportes', 'Academica')),
    hours INTEGER DEFAULT 0
);

-- AFI REGISTRATIONS
CREATE TABLE IF NOT EXISTS AFI_Registration (
    id_registration INTEGER PRIMARY KEY AUTOINCREMENT,
    enrollment INTEGER NOT NULL,
    id_afi INTEGER NOT NULL,
    registration_date TEXT DEFAULT (DATE('now')),
    attendance TEXT CHECK(attendance IN ('Si', 'No')) DEFAULT 'No',
    FOREIGN KEY (enrollment) REFERENCES Student(enrollment),
    FOREIGN KEY (id_afi) REFERENCES AFI(id_afi)
);
