CREATE TABLE students (
    student_id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(50),
    final_year INT,
    fine INT
);

CREATE TABLE items (
    code VARCHAR(10) PRIMARY KEY,
    name VARCHAR(50),
    quantity INT
);

-- INSERT
INSERT INTO students VALUES ('ST001', 'Ali', 0, 0);
INSERT INTO students VALUES ('ST002', 'Ahmed', 1, 0);
INSERT INTO items VALUES ('ITM02401', 'Arduino Kit', 3);
INSERT INTO items VALUES ('ITM02402', 'Ultrasonic Sensor', 5);

-- SELECT
SELECT * FROM students;
SELECT * FROM items;

-- UPDATE
UPDATE students SET fine = 90 WHERE student_id = 'ST001';
UPDATE items SET quantity = 2 WHERE code = 'ITM02401';

-- DELETE
DELETE FROM students WHERE student_id = 'ST002';
DELETE FROM items WHERE code = 'ITM02402';