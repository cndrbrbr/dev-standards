#!/usr/bin/env bats
@test "add_one returns increment" {
  source "$BATS_TEST_DIRNAME/../example.sh"
  run add_one 2
  [ "$status" -eq 0 ]
  [ "$output" = 3 ]
}
