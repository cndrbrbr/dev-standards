import test from 'node:test';
import assert from 'node:assert/strict';
import { addOne } from './example.js';
test('increments', () => assert.equal(addOne(2), 3));
