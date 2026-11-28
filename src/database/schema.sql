CREATE TABLE IF NOT EXISTS pessoas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    matricula TEXT NOT NULL UNIQUE,
    tipo TEXT NOT NULL, -- 'ALUNO' ou 'FUNCIONARIO'
    turma TEXT,
    saldo REAL DEFAULT 0.0,
    cargo TEXT,
    turno TEXT
);
