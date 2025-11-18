package com.example.api;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HelloController {

    @GetMapping("/")
    public MessageResponse handler(@RequestParam(value = "name", required = false) String name) {
        if (name == null) {
            name = "World";
        }
        String message = "Hello " + name.strip() + "!";
        return new MessageResponse(message);
    }
}
