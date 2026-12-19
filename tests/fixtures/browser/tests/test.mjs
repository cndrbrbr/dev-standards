import { increment } from '../example.mjs';
const result = [];
const count = document.querySelector('#count');
const button = document.querySelector('#increment');
button.addEventListener('click', () => increment(count));
button.click();
result.push({name:'click increments visible count',status:count.textContent === '3' ? 'passed' : 'failed'});
document.querySelector('#standards-test-report').textContent = JSON.stringify(result);
