// Taskwarrior - Rust Implementation
// Copyright 2006 - 2021, Tomas Babej, Paul Beckingham, Federico Hernandez.
// MIT License

mod cli;
mod columns;
mod commands;
mod config;
mod context;
mod datetime;
mod duration;
mod eval;
mod filter;
mod lexer;
mod table;
mod task;
mod tdb;
mod variant;

use context::Context;
use std::process;

#[cfg(unix)]
extern crate libc;

const VERSION: &str = "3.0.0";
const PACKAGE: &str = "task";

fn main() {
    // Ignore SIGPIPE
    #[cfg(unix)]
    unsafe {
        libc::signal(libc::SIGPIPE, libc::SIG_IGN);
    }

    let args: Vec<String> = std::env::args().collect();

    // Lightweight version checking
    if args.len() == 2 && args[1] == "--version" {
        println!("{}", VERSION);
        process::exit(0);
    }

    let result = run(&args);
    process::exit(result);
}

fn run(args: &[String]) -> i32 {
    let mut ctx = match Context::new() {
        Ok(c) => c,
        Err(e) => {
            eprintln!("{}", e);
            return -1;
        }
    };

    match ctx.initialize(args) {
        Ok(0) => {}
        Ok(status) => return status,
        Err(e) => {
            eprintln!("{}", e);
            return -1;
        }
    }

    match ctx.run() {
        Ok(status) => status,
        Err(e) => {
            eprintln!("{}", e);
            -1
        }
    }
}
