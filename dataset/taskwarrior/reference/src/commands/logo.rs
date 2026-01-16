use crate::commands::{Category, Command};
use crate::context::Context;

pub struct CmdLogo;
impl CmdLogo { pub fn new() -> Self { CmdLogo } }

impl Command for CmdLogo {
    fn keyword(&self) -> &str { "logo" }
    fn usage(&self) -> &str { "task logo" }
    fn description(&self) -> &str { "Displays the Taskwarrior logo" }
    fn read_only(&self) -> bool { true }
    fn displays_id(&self) -> bool { false }
    fn needs_gc(&self) -> bool { false }
    fn needs_recur_update(&self) -> bool { false }
    fn uses_context(&self) -> bool { false }
    fn accepts_filter(&self) -> bool { false }
    fn accepts_modifications(&self) -> bool { false }
    fn accepts_miscellaneous(&self) -> bool { false }
    fn category(&self) -> Category { Category::Misc }

    fn execute(&self, _ctx: &mut Context, output: &mut String) -> Result<i32, String> {
        // Taskwarrior logo in ASCII art
        output.push_str(r#"
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║       _____         _                                    ║
    ║      |_   _|_ _ ___| | ____      ____ _ _ __ _ __ _  ___ ║
    ║        | |/ _` / __| |/ /\ \ /\ / / _` | '__| '__| |/ _ \║
    ║        | | (_| \__ \   <  \ V  V / (_| | |  | |  | | (_) ║
    ║        |_|\__,_|___/_|\_\  \_/\_/ \__,_|_|  |_|  |_|\___/║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
"#);
        Ok(0)
    }
}
