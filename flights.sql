PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS flights (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  flight_number TEXT NOT NULL UNIQUE,
  airline TEXT NOT NULL,
  origin TEXT NOT NULL,
  destination TEXT NOT NULL,
  departure_iso TEXT NOT NULL,
  arrival_iso TEXT NOT NULL,
  duration_min INTEGER NOT NULL,
  price_real REAL NOT NULL,
  base_price REAL,
  seats_total INTEGER NOT NULL,
  seats_available INTEGER NOT NULL,
  flight_date TEXT NOT NULL
);

INSERT INTO flights (flight_number, airline, origin, destination, departure_iso, arrival_iso, duration_min, price_real, base_price, seats_total, seats_available, flight_date) VALUES
('AI101','AirIndia','Hyderabad','Bengaluru','2025-12-01T06:30:00','2025-12-01T07:40:00',70,3200.00,3200.00,180,50,'2025-12-01'),
('6E212','IndiGo','Hyderabad','Mumbai','2025-12-01T09:00:00','2025-12-01T10:45:00',105,4200.00,4200.00,180,30,'2025-12-01'),
('SG303','SpiceJet','Bengaluru','Chennai','2025-12-02T14:00:00','2025-12-02T15:10:00',70,2500.00,2500.00,150,75,'2025-12-02'),
('AI404','AirIndia','Mumbai','Kolkata','2025-12-03T05:30:00','2025-12-03T08:00:00',150,5600.00,5600.00,200,120,'2025-12-03'),
('6E505','IndiGo','Kolkata','Hyderabad','2025-12-03T11:00:00','2025-12-03T13:05:00',125,4100.00,4100.00,180,60,'2025-12-03'),
('SG606','SpiceJet','Delhi','Mumbai','2025-12-04T07:00:00','2025-12-04T08:45:00',1053000,3900.00,3900.00,170,20,'2025-12-04'),
('AI707','AirIndia','Hyderabad','Chennai','2025-12-01T18:00:00','2025-12-01T19:10:00',70,2800.00,2800.00,180,10,'2025-12-01'),
('6E808','IndiGo','Hyderabad','Bengaluru','2025-12-01T21:00:00','2025-12-01T22:10:00',70,.00,3000.00,180,90,'2025-12-01');
