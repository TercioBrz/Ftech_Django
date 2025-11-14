DO
$$
DECLARE
    tbl text;
    seq text;
    new_value bigint;
BEGIN
    FOR tbl IN
        SELECT tablename
        FROM pg_tables
        WHERE schemaname = 'public'
          AND tablename NOT LIKE 'django%'
          AND tablename NOT LIKE 'auth%'
    LOOP
        -- pegar sequence associada ao id
        SELECT pg_get_serial_sequence(tbl, 'id') INTO seq;

        IF seq IS NOT NULL THEN
            EXECUTE format('SELECT COALESCE(MAX(id), 0) + 1 FROM %I', tbl) INTO new_value;
            RAISE NOTICE 'Tabela %, novo valor da seq: %', tbl, new_value;
            EXECUTE format('ALTER SEQUENCE %s RESTART WITH %s', seq, new_value);
        ELSE
            RAISE NOTICE 'Tabela % não possui sequence vinculada a id', tbl;
        END IF;

    END LOOP;
END
$$;
