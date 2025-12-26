DROP TABLE IF EXISTS Kids;
CREATE TABLE Kids (
	KidID INTEGER PRIMARY KEY,
	Name Text
);

INSERT INTO Kids (KidID, Name)
VALUES (1, 'EldestKid'),
(2, 'MiddleKid'),
(3, 'YoungestKid')
;


DROP TABLE IF EXISTS Teardown;

CREATE TABLE Teardown (
	KidID INTEGER FORGIEN KEY REFERENCES Kids(KidID),
	Minutes INTEGER
);

INSERT INTO Teardown (KidID, Minutes)
VALUES (1, 15),
(2, 15),
(3, 15)
;
