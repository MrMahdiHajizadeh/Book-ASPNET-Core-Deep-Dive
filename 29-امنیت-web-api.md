# ۲۹. Securing Web API

## JWT (JSON Web Token)
توکن Self-verifying با ساختار: `Header.Payload.Signature`

## تولید JWT
```csharp
var key = new SymmetricSecurityKey(Encoding.UTF8.GetBytes("SuperSecretKey123!"));
var creds = new SigningCredentials(key, SecurityAlgorithms.HmacSha256);
var token = new JwtSecurityToken(
    claims: new[] { new Claim(ClaimTypes.Name, "admin"), new Claim(ClaimTypes.Role, "Admin") },
    expires: DateTime.Now.AddHours(1),
    signingCredentials: creds);
var jwt = new JwtSecurityTokenHandler().WriteToken(token);
```

## مصرف JWT
```csharp
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(o => o.TokenValidationParameters = new TokenValidationParameters {
        ValidateIssuerSigningKey = true,
        IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes("SuperSecretKey123!")),
        ValidateIssuer = false, ValidateAudience = false
    });
```
کلاینت Token را در Header ارسال می‌کند:  
`Authorization: Bearer eyJhbGciOiJI...`

## Key Points
- JWT اطلاعات را رمزنگاری نمی‌کند — فقط امضا می‌کند
- همیشه `exp` را تنظیم کنید
- Secret Key باید امن نگهداری شود
- Cookie Auth → Web App | JWT → Web API
