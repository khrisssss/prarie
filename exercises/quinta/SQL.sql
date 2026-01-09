CREATE TABLE city (
    id INT PRIMARY KEY,
    city_name VARCHAR(100) NOT NULL,
    latitude DECIMAL(8,4),
    longitude DECIMAL(8,4)
);


INSERT INTO city (id, city_name, latitude, longitude) VALUES
(1, 'Manila', 14.5995, 120.9842),
(2, 'Cebu City', 10.3157, 123.8854),
(3, 'Davao City', 7.1907, 125.4553),
(4, 'Baguio', 16.4023, 120.5960),
(5, 'Iloilo City', 10.7202, 122.5621);


CREATE TABLE people (
    id INT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    dob DATE NOT NULL,
    height_cm INT,
    city_of_birth_id INT,
    city_residence_id INT,
    FOREIGN KEY (city_of_birth_id) REFERENCES city(id),
    FOREIGN KEY (city_residence_id) REFERENCES city(id)
);

INSERT INTO people (id, first_name, last_name, dob, height_cm, city_of_birth_id, city_residence_id) VALUES
(1, 'Juan', 'Santos', '1992-03-15', 170, 1, 2),
(2, 'Maria', 'Reyes', '1988-07-22', 158, 3, 1),
(3, 'Jose', 'Cruz', '1995-11-05', 175, 4, 2),
(4, 'Ana', 'Dela Cruz', '1990-01-19', 162, 5, 3),
(5, 'Mark', 'Villanueva', '1998-09-30', 180, 2, 4),
(6, 'Katrina', 'Lopez', '1993-04-12', 155, 1, 5),
(7, 'Paolo', 'Garcia', '1987-12-03', 172, 3, 4),
(8, 'Liza', 'Torres', '1999-06-18', 160, 4, 1),
(9, 'Ramon', 'Flores', '1991-02-27', 168, 5, 2),
(10, 'Grace', 'Mendoza', '1996-10-14', 157, 2, 3),
(11, 'Allan', 'Bautista', '1989-05-09', 173, 1, 4),
(12, 'Jenny', 'Aquino', '1994-08-25', 159, 3, 5),
(13, 'Christian', 'Navarro', '1997-03-03', 178, 4, 2),
(14, 'Rhea', 'Domingo', '1990-12-29', 161, 5, 1),
(15, 'Kevin', 'Marquez', '1993-09-11', 174, 2, 5),
(16, 'Shiela', 'Ramos', '1992-02-06', 156, 1, 3),
(17, 'Bryan', 'Fernandez', '1998-07-01', 181, 3, 4),
(18, 'Nicole', 'Santiago', '1995-04-20', 163, 4, 5),
(19, 'Adrian', 'Castillo', '1986-11-17', 169, 5, 1),
(20, 'Bea', 'Gutierrez', '1999-01-08', 158, 1, 2);


SELECT * FROM people;
SELECT * FROM city;