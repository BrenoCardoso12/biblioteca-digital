package org.brenocardoso.biblioteca.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController
@CrossOrigin(origins = "*")
public class AuthController {

    private static final String EMAIL = "admin@admin.com";
    private static final String SENHA = "123456";

    @PostMapping("/auth/login")
    public ResponseEntity<?> login(@RequestBody Map<String, String> body) {
        if (EMAIL.equals(body.get("email")) && SENHA.equals(body.get("senha"))) {
            return ResponseEntity.ok(Map.of(
                "token", "biblioteca-token",
                "user", Map.of("id", 1, "nome", "Administrador", "email", EMAIL, "perfil", "ADMIN")
            ));
        }
        return ResponseEntity.status(401).body(Map.of("erro", "E-mail ou senha invalidos."));
    }

    @GetMapping("/usuarios")
    public ResponseEntity<?> usuarios() {
        return ResponseEntity.ok(java.util.List.of(
            Map.of("id", 1, "nome", "Administrador", "email", EMAIL, "perfil", "ADMIN")
        ));
    }
}
