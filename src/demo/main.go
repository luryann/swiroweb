//go:build js && wasm

// Command demo is swiro's own workout and meet-file code, built to run in the
// browser for the marketing site. tools/build-demo.sh copies the workout parser
// out of the server module so this stays the same code the product runs.
package main

import (
	"encoding/json"
	"syscall/js"

	training "swiro-demo/workout"

	"github.com/luryann/swiro/meetfiles"
)

func reply(v any) any {
	b, err := json.Marshal(v)
	if err != nil {
		return `{"error":"could not read that"}`
	}
	return string(b)
}

// workout(text, course) returns sections, line errors and totals.
func workout(_ js.Value, args []js.Value) any {
	course, err := training.NormalizeCourse(args[1].String())
	if err != nil {
		course = training.CourseSCY
	}
	res := training.ParseQuickEntry(args[0].String(), "Gold", "Silver", "Bronze", "Senior", "Junior")
	return reply(map[string]any{
		"sections": res.Sections, "errors": res.Errors,
		"totals": training.ComputeTotals(res.Sections, course),
	})
}

// meet(name, bytes, ...) reads the host's .hyv, .ev3 or .zip files.
func meet(_ js.Value, args []js.Value) any {
	var files []meetfiles.SourceFile
	for i := 0; i+1 < len(args); i += 2 {
		b := make([]byte, args[i+1].Get("length").Int())
		js.CopyBytesToGo(b, args[i+1])
		files = append(files, meetfiles.SourceFile{Name: args[i].String(), Content: b})
	}
	def, warnings, err := meetfiles.ParseMeetEvents(files)
	if err != nil {
		return reply(map[string]any{"error": err.Error()})
	}
	return reply(map[string]any{"meet": def, "warnings": warnings})
}

func main() {
	js.Global().Set("swiroWorkout", js.FuncOf(workout))
	js.Global().Set("swiroMeet", js.FuncOf(meet))
	select {}
}
