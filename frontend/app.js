const express = require('express');
const axios = require('axios');
const app = express();

app.set('view engine', 'ejs');
app.use(express.urlencoded({ extended: true }));
app.use(express.json());

app.get('/', (req, res) => {
    res.render('index');
});

app.post('/submit', async (req, res) => {
    try {
        // 'backend' is the service name defined in docker-compose.yml
        const response = await axios.post('http://backend:5000/submittodoitem', req.body);
        res.send(`<h1>${response.data.message}</h1><a href="/">Go Back</a>`);
    } catch (error) {
        res.status(500).send("Error connecting to Backend");
    }
});

app.listen(3000, () => console.log('Frontend running on port 3000'));