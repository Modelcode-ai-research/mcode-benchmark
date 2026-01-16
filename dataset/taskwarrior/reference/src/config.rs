// Configuration system

use std::collections::HashMap;
use std::fs;
use std::path::Path;

pub struct Configuration {
    data: HashMap<String, String>,
}

impl Default for Configuration {
    fn default() -> Self {
        Self::new()
    }
}

impl Configuration {
    pub fn new() -> Self {
        let mut config = Configuration {
            data: HashMap::new(),
        };
        config.parse_defaults();
        config
    }

    pub fn parse_defaults(&mut self) {
        // Parse default configuration
        let defaults = get_default_configuration();
        self.parse(&defaults);
    }

    pub fn parse(&mut self, content: &str) {
        for line in content.lines() {
            let line = line.trim();

            // Skip empty lines and comments
            if line.is_empty() || line.starts_with('#') {
                continue;
            }

            // Parse key=value
            if let Some(eq_pos) = line.find('=') {
                let key = line[..eq_pos].trim();
                let value = line[eq_pos + 1..].trim();

                // Handle comments after value
                let value = if let Some(hash_pos) = value.find('#') {
                    value[..hash_pos].trim()
                } else {
                    value
                };

                self.data.insert(key.to_string(), value.to_string());
            }
        }
    }

    pub fn load(&mut self, path: &Path) -> Result<(), String> {
        if path.exists() {
            let content =
                fs::read_to_string(path).map_err(|e| format!("Failed to read config: {}", e))?;
            self.parse(&content);
        }
        Ok(())
    }

    pub fn get(&self, key: &str) -> String {
        self.data.get(key).cloned().unwrap_or_default()
    }

    pub fn get_boolean(&self, key: &str) -> bool {
        let value = self.get(key).to_lowercase();
        matches!(value.as_str(), "1" | "true" | "yes" | "on" | "y")
    }

    pub fn get_integer(&self, key: &str) -> i64 {
        self.get(key).parse().unwrap_or(0)
    }

    pub fn get_real(&self, key: &str) -> f64 {
        self.get(key).parse().unwrap_or(0.0)
    }

    pub fn get_list(&self, key: &str) -> Vec<String> {
        let value = self.get(key);
        if value.is_empty() {
            Vec::new()
        } else {
            value.split(',').map(|s| s.trim().to_string()).collect()
        }
    }

    pub fn has(&self, key: &str) -> bool {
        self.data.contains_key(key)
    }

    pub fn set(&mut self, key: &str, value: &str) {
        self.data.insert(key.to_string(), value.to_string());
    }

    pub fn set_integer(&mut self, key: &str, value: i64) {
        self.set(key, &value.to_string());
    }

    pub fn set_boolean(&mut self, key: &str, value: bool) {
        self.set(key, if value { "1" } else { "0" });
    }

    pub fn all(&self) -> &HashMap<String, String> {
        &self.data
    }

    pub fn get_all(&self) -> &HashMap<String, String> {
        &self.data
    }

    pub fn iter(&self) -> impl Iterator<Item = (&String, &String)> {
        self.data.iter()
    }
}

fn get_default_configuration() -> String {
    r#"# Taskwarrior program configuration file.
# For more documentation, see https://taskwarrior.org or try 'man task', 'man task-color',
# 'man task-sync' or 'man taskrc'

# Files
data.location=~/.task
gc=1
exit.on.missing.db=0
hooks=1

# Terminal
detection=1
defaultwidth=80
defaultheight=24
avoidlastcolumn=0
hyphenate=1
reserved.lines=1

# Miscellaneous
verbose=affected,blank,context,edit,header,footnote,label,new-id,news,project,special,sync,override,recur
confirmation=1
recurrence=1
recurrence.confirmation=prompt
allow.empty.filter=1
indent.annotation=2
indent.report=0
row.padding=0
column.padding=1
bulk=3
nag=You have more urgent tasks.
search.case.sensitive=1
active.indicator=*
tag.indicator=+
dependency.indicator=D
recurrence.indicator=R
recurrence.limit=1
regex=1
xterm.title=0
expressions=infix
json.array=1
abbreviation.minimum=2
news.version=
purge.on-sync=0

# Dates
dateformat=Y-M-D
dateformat.holiday=YMD
dateformat.edit=Y-M-D H:N:S
dateformat.info=Y-M-D H:N:S
dateformat.report=
dateformat.annotation=
date.iso=1
weekstart=sunday
displayweeknumber=1
due=7

# Calendar controls
calendar.legend=1
calendar.details=sparse
calendar.details.report=list
calendar.offset=0
calendar.offset.value=-1
calendar.holidays=none

# Journal controls
journal.time=0
journal.time.start.annotation=Started task
journal.time.stop.annotation=Stopped task
journal.info=1

# Dependency controls
dependency.reminder=1
dependency.confirmation=1

# Urgency Coefficients
urgency.user.tag.next.coefficient=15.0
urgency.due.coefficient=12.0
urgency.blocking.coefficient=8.0
urgency.active.coefficient=4.0
urgency.scheduled.coefficient=5.0
urgency.age.coefficient=2.0
urgency.annotations.coefficient=1.0
urgency.tags.coefficient=1.0
urgency.project.coefficient=1.0
urgency.blocked.coefficient=-5.0
urgency.waiting.coefficient=-3.0
urgency.inherit=0
urgency.age.max=365

# Color controls
color=1

# General decoration
rule.color.merge=1
color.label=
color.label.sort=
color.alternate=on gray2
color.header=color3
color.footnote=color3
color.warning=bold red
color.error=white on red
color.debug=color4

# Task state
color.completed=
color.deleted=
color.active=rgb555 on rgb410
color.recurring=rgb013
color.scheduled=on rgb001
color.until=
color.blocked=white on color8
color.blocking=black on color15

# Project
color.project.none=

# Priority UDA
color.uda.priority.H=color255
color.uda.priority.L=color245
color.uda.priority.M=color250

# Tags
color.tag.next=rgb440
color.tag.none=
color.tagged=rgb031

# Due
color.due.today=rgb400
color.due=color1
color.overdue=color9

# Report: burndown
color.burndown.done=on rgb010
color.burndown.pending=on color9
color.burndown.started=on color11

# Report: history
color.history.add=color0 on rgb500
color.history.delete=color0 on rgb550
color.history.done=color0 on rgb050

# Report: summary
color.summary.background=white on color0
color.summary.bar=black on rgb141

# Command: calendar
color.calendar.due.today=color15 on color1
color.calendar.due=color0 on color1
color.calendar.holiday=color0 on color11
color.calendar.scheduled=rgb013 on color15
color.calendar.overdue=color0 on color9
color.calendar.today=color15 on rgb013
color.calendar.weekend=on color235
color.calendar.weeknumber=rgb013

# Command: sync
color.sync.added=rgb010
color.sync.changed=color11
color.sync.rejected=color9

# Command: undo
color.undo.after=color2
color.undo.before=color1

# UDA priority
uda.priority.type=string
uda.priority.label=Priority
uda.priority.values=H,M,L,
urgency.uda.priority.H.coefficient=6.0
urgency.uda.priority.M.coefficient=3.9
urgency.uda.priority.L.coefficient=1.8

default.command=next
default.timesheet.filter=( +PENDING and start.after:now-4wks ) or ( +COMPLETED and end.after:now-4wks )

_forcecolor=0
complete.all.tags=0
list.all.projects=0
summary.all.projects=0
list.all.tags=0
print.empty.columns=0
debug=0
sugar=1
obfuscate=0
fontunderline=1

# Aliases
alias.rm=delete
alias.history=history.monthly
alias.ghistory=ghistory.monthly
alias.burndown=burndown.weekly

# Reports
report.long.description=All details of tasks
report.long.labels=ID,A,Created,Mod,Deps,P,Project,Tags,Recur,Wait,Sched,Due,Until,Description
report.long.columns=id,start.active,entry,modified.age,depends,priority,project,tags,recur,wait.remaining,scheduled,due,until,description
report.long.filter=status:pending -WAITING
report.long.sort=modified-
report.long.context=1

report.list.description=Most details of tasks
report.list.labels=ID,Active,Age,D,P,Project,Tags,R,Sch,Due,Until,Description,Urg
report.list.columns=id,start.age,entry.age,depends.indicator,priority,project,tags,recur.indicator,scheduled.countdown,due,until.remaining,description.count,urgency
report.list.filter=status:pending -WAITING
report.list.sort=start-,due+,project+,urgency-
report.list.context=1

report.ls.description=Few details of tasks
report.ls.labels=ID,A,D,Project,Tags,R,Wait,S,Due,Until,Description
report.ls.columns=id,start.active,depends.indicator,project,tags,recur.indicator,wait.remaining,scheduled.countdown,due.countdown,until.countdown,description.count
report.ls.filter=status:pending -WAITING
report.ls.sort=start-,description+
report.ls.context=1

report.minimal.description=Minimal details of tasks
report.minimal.labels=ID,Project,Tags,Description
report.minimal.columns=id,project,tags.count,description.count
report.minimal.filter=status:pending -WAITING
report.minimal.sort=project+/,description+
report.minimal.context=1

report.newest.description=Newest tasks
report.newest.labels=ID,Active,Created,Age,Mod,D,P,Project,Tags,R,Wait,Sch,Due,Until,Description
report.newest.columns=id,start.age,entry,entry.age,modified.age,depends.indicator,priority,project,tags,recur.indicator,wait.remaining,scheduled.countdown,due,until.age,description
report.newest.filter=status:pending -WAITING
report.newest.sort=entry-
report.newest.context=1

report.oldest.description=Oldest tasks
report.oldest.labels=ID,Active,Created,Age,Mod,D,P,Project,Tags,R,Wait,Sch,Due,Until,Description
report.oldest.columns=id,start.age,entry,entry.age,modified.age,depends.indicator,priority,project,tags,recur.indicator,wait.remaining,scheduled.countdown,due,until.age,description
report.oldest.filter=status:pending -WAITING
report.oldest.sort=entry+
report.oldest.context=1

report.overdue.description=Overdue tasks
report.overdue.labels=ID,Active,Age,Deps,P,Project,Tag,R,S,Due,Until,Description,Urg
report.overdue.columns=id,start.age,entry.age,depends,priority,project,tags,recur.indicator,scheduled.countdown,due,until,description,urgency
report.overdue.filter=status:pending -WAITING +OVERDUE
report.overdue.sort=urgency-,due+
report.overdue.context=1

report.active.description=Active tasks
report.active.labels=ID,Started,Active,Age,D,P,Project,Tags,Recur,W,Sch,Due,Until,Description
report.active.columns=id,start,start.age,entry.age,depends.indicator,priority,project,tags,recur,wait,scheduled.remaining,due,until,description
report.active.filter=status:pending -WAITING +ACTIVE
report.active.sort=project+,start+
report.active.context=1

report.completed.description=Completed tasks
report.completed.labels=ID,UUID,Created,Completed,Age,Deps,P,Project,Tags,R,Due,Description
report.completed.columns=id,uuid.short,entry,end,entry.age,depends,priority,project,tags,recur.indicator,due,description
report.completed.filter=status:completed -WAITING
report.completed.sort=end+
report.completed.context=1

report.recurring.description=Recurring Tasks
report.recurring.labels=ID,Active,Age,D,P,Parent,Project,Tags,Recur,Sch,Due,Until,Description,Urg
report.recurring.columns=id,start.age,entry.age,depends.indicator,priority,parent.short,project,tags,recur,scheduled.countdown,due,until.remaining,description,urgency
report.recurring.filter=(status:pending -WAITING +CHILD) or (status:recurring -WAITING +PARENT)
report.recurring.sort=due+,urgency-,entry+
report.recurring.context=1

report.waiting.description=Waiting (hidden) tasks
report.waiting.labels=ID,A,Age,D,P,Project,Tags,R,Wait,Remaining,Sched,Due,Until,Description
report.waiting.columns=id,start.active,entry.age,depends.indicator,priority,project,tags,recur.indicator,wait,wait.remaining,scheduled,due,until,description
report.waiting.filter=+WAITING
report.waiting.sort=due+,wait+,entry+
report.waiting.context=1

report.all.description=All tasks
report.all.labels=ID,St,UUID,A,Age,Done,D,P,Project,Tags,R,Wait,Sch,Due,Until,Description
report.all.columns=id,status.short,uuid.short,start.active,entry.age,end.age,depends.indicator,priority,project.parent,tags.count,recur.indicator,wait.remaining,scheduled.remaining,due,until.remaining,description
report.all.sort=entry-
report.all.context=1

report.next.description=Most urgent tasks
report.next.labels=ID,Active,Age,Deps,P,Project,Tag,Recur,S,Due,Until,Description,Urg
report.next.columns=id,start.age,entry.age,depends,priority,project,tags,recur,scheduled.countdown,due.relative,until.remaining,description,urgency
report.next.filter=status:pending -WAITING limit:page
report.next.sort=urgency-
report.next.context=1

report.ready.description=Most urgent actionable tasks
report.ready.labels=ID,Active,Age,D,P,Project,Tags,R,S,Due,Until,Description,Urg
report.ready.columns=id,start.age,entry.age,depends.indicator,priority,project,tags,recur.indicator,scheduled.countdown,due.countdown,until.remaining,description,urgency
report.ready.filter=+READY
report.ready.sort=start-,urgency-
report.ready.context=1

report.blocked.description=Blocked tasks
report.blocked.columns=id,depends,project,priority,due,start.active,entry.age,description
report.blocked.labels=ID,Deps,Proj,Pri,Due,Active,Age,Description
report.blocked.sort=due+,priority-,start-,project+
report.blocked.filter=status:pending -WAITING +BLOCKED
report.blocked.context=1

report.unblocked.description=Unblocked tasks
report.unblocked.columns=id,depends,project,priority,due,start.active,entry.age,description
report.unblocked.labels=ID,Deps,Proj,Pri,Due,Active,Age,Description
report.unblocked.sort=due+,priority-,start-,project+
report.unblocked.filter=status:pending -WAITING -BLOCKED
report.unblocked.context=1

report.blocking.description=Blocking tasks
report.blocking.labels=ID,UUID,A,Deps,Project,Tags,R,W,Sch,Due,Until,Description,Urg
report.blocking.columns=id,uuid.short,start.active,depends,project,tags,recur,wait,scheduled.remaining,due.relative,until.remaining,description.count,urgency
report.blocking.sort=urgency-,due+,entry+
report.blocking.filter=status:pending -WAITING +BLOCKING
report.blocking.context=1

report.timesheet.filter=(+PENDING -WAITING start.after:now-4wks) or (+COMPLETED -WAITING end.after:now-4wks)
report.timesheet.context=0

rule.precedence.color=deleted,completed,active,keyword.,tag.,project.,overdue,scheduled,due.today,due,blocked,blocking,recurring,tagged,uda.
"#.to_string()
}
